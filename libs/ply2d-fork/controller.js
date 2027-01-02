// FORK MINIMO ply2d controller (fabrica-de-videos, prueba slug 20270101-ply2d-prueba-60)
// Recorte: FORK SEEKABLE — se elimina el loop de tiempo real (tick/schedule/rAF).
// La pose entra SOLO por setPose() + render() desde un proxy GSAP (funcion de t).
// interactive, autoSpin, tilt, shatter y explode quedan inertes por diseno.
import { clamp, dampedSpring, packRgba, parseColor, rotZXY, wrapAngle } from "./math.js";
import { applyOutlines, drawProjectedShadow, drawVolumeInverse, makeLight } from "./raster.js";
import { createStage } from "./stage.js";
const DEFAULT_SPIN = 0.5;
const DEFAULT_LIGHT = [-0.52, -0.40, 0.75];
export function resolveAutoSpin(autoSpin) {
    if (autoSpin === true)
        return DEFAULT_SPIN;
    if (typeof autoSpin === "number" && Number.isFinite(autoSpin))
        return autoSpin;
    return 0;
}
export function resolveInteraction(interactive) {
    if (!interactive)
        return { drag: false, tilt: false, light: false, shatter: false, keyboard: false };
    if (interactive === true)
        return { drag: true, tilt: true, light: false, shatter: false, keyboard: true };
    return {
        drag: interactive.drag ?? true,
        tilt: interactive.tilt ?? true,
        light: interactive.light ?? false,
        shatter: interactive.shatter ?? false,
        keyboard: interactive.keyboard ?? true,
    };
}
export function resolveOutline(outline, isSpread) {
    if (outline === false)
        return null;
    if (outline === undefined || outline === true)
        return { isSpread };
    if (typeof outline === "number" || typeof outline === "string" || Array.isArray(outline)) {
        return { outlineCol: parseColor(outline), isSpread };
    }
    return {
        outlineCol: outline.color !== undefined ? parseColor(outline.color) : undefined,
        creaseCol: outline.crease !== undefined ? parseColor(outline.crease) : undefined,
        sliceRimCol: outline.sliceRim !== undefined ? parseColor(outline.sliceRim) : undefined,
        creaseDepth: outline.creaseDepth,
        isSpread,
    };
}
export function resolveShadow(shadow, bgPacked, originX, originY, squash) {
    if (shadow === false)
        return null;
    const defNear = bgPacked === 0 ? packRgba(20, 24, 32, 68) : packRgba(196, 202, 212);
    const defFar = bgPacked === 0 ? packRgba(20, 24, 32, 34) : packRgba(222, 226, 234);
    if (shadow === undefined || shadow === true) {
        return { originX, originY, squash, nearCol: defNear, farCol: defFar };
    }
    return {
        originX,
        originY,
        squash,
        nearCol: shadow.near !== undefined ? parseColor(shadow.near) : defNear,
        farCol: shadow.far !== undefined ? parseColor(shadow.far) : defFar,
        shiftX: shadow.offset?.[0],
        shiftY: shadow.offset?.[1],
        dither: shadow.dither,
        stride: shadow.stride,
    };
}
function fitSize(vol, requested) {
    if (typeof requested === "number")
        return [Math.max(8, Math.round(requested)), Math.max(8, Math.round(requested))];
    if (Array.isArray(requested))
        return [Math.max(8, Math.round(requested[0])), Math.max(8, Math.round(requested[1]))];
    if (!vol)
        return [64, 64];
    const diag = Math.ceil(Math.hypot(vol.w, vol.l)) + 14;
    const h = Math.ceil(diag * 0.78 + vol.h * 1.15) + 12;
    const s = Math.max(32, diag, h);
    return [s, s];
}
function prefersReducedMotion() {
    if (typeof globalThis.matchMedia !== "function")
        return false;
    return globalThis.matchMedia("(prefers-reduced-motion: reduce)").matches;
}
/**
 * Mount an interactive, zero-WebGL sprite-stack turntable onto a `<canvas>`.
 * Renders at 1x art pixels and blits once at integer scale with `imageSmoothingEnabled = false`.
 *
 * @example
 * const ctrl = createSpriteStack(canvas, { volume, scale: 6, interactive: true, autoSpin: true });
 * ctrl.explode();
 * ctrl.destroy();
 */
export function createSpriteStack(canvas, initial = {}) {
    let opts = { ...initial };
    let volume = initial.volume ?? null;
    let [aw, ah] = fitSize(volume, opts.size);
    let scale = Math.max(1, Math.round(opts.scale ?? 4));
    let stage = createStage(aw, ah);
    let offCanvas = null;
    let offCtx = null;
    let offImg = null;
    const ensureBuffers = () => {
        const [nw, nh] = fitSize(volume, opts.size);
        scale = Math.max(1, Math.round(opts.scale ?? 4));
        if (nw !== aw || nh !== ah) {
            aw = nw;
            ah = nh;
            stage = createStage(aw, ah);
            offCanvas = null;
            offCtx = null;
            offImg = null;
        }
        const dw = aw * scale, dh = ah * scale;
        if (canvas.width !== dw)
            canvas.width = dw;
        if (canvas.height !== dh)
            canvas.height = dh;
        if (!offCanvas && typeof document !== "undefined") {
            const c = document.createElement("canvas");
            c.width = aw;
            c.height = ah;
            const ctx = c.getContext("2d");
            if (ctx) {
                offCanvas = c;
                offCtx = ctx;
                offImg = ctx.createImageData(aw, ah);
            }
        }
    };
    let yaw = initial.yaw ?? 0.55;
    let pitch = initial.pitch ?? 0;
    let roll = initial.roll ?? 0;
    let emittedYaw = yaw, emittedPitch = pitch, emittedRoll = roll;
    let yawVel = 0;
    let hoverX = 0, hoverY = 0, hovering = false;
    let tiltPitch = 0, tiltRoll = 0;
    let lightDir = initial.lightDir ? [...initial.lightDir] : [...DEFAULT_LIGHT];
    let spreadOffset = 0, spreadVel = 0;
    let dragging = false;
    let pointerId = -1;
    let lastClientX = 0, lastClientY = 0;
    let dragDist = 0;
    let inView = true;
    let destroyed = false;
    let dirty = true;
    const isReduced = () => (opts.reducedMotion ?? true) && prefersReducedMotion();
    const render = () => {
        ensureBuffers();
        const squash = opts.squash ?? 0.68;
        const spacing = opts.spacing ?? 1.0;
        const bg = opts.background !== undefined ? parseColor(opts.background) : 0;
        const totalSpread = Math.max(0.1, (opts.spread ?? 1.0) + spreadOffset);
        stage.clear(bg);
        if (volume) {
            const M = rotZXY(yaw, pitch + tiltPitch, roll + tiltRoll);
            const [px, py, pz] = volume.pivot;
            const bx = -(M[0] * px + M[1] * py + M[2] * pz);
            const by = -(M[3] * px + M[4] * py + M[5] * pz);
            const bz = -(M[6] * px + M[7] * py + M[8] * pz);
            const ox = aw * 0.5;
            const oy = ah * 0.5 + volume.h * spacing * 0.3;
            const light = makeLight(lightDir, squash);
            const inst = { vol: volume, M, bx, by, bz, partId: 1, sliceSpread: totalSpread, spreadZ0: volume.h * 0.45 };
            const shadowOpts = resolveShadow(opts.shadow, bg, ox, oy, squash);
            if (shadowOpts)
                drawProjectedShadow(stage, [inst], shadowOpts);
            drawVolumeInverse(stage, volume, inst, {
                originX: ox, originY: oy, squash, lift: spacing, light,
                planeHysteresis: opts.planeHysteresis ?? 0,
            });
            const outlineOpts = resolveOutline(opts.outline, totalSpread > 1.05);
            if (outlineOpts)
                applyOutlines(stage, outlineOpts);
        }
        const displayCtx = canvas.getContext("2d");
        if (displayCtx && offCanvas && offCtx && offImg) {
            offImg.data.set(new Uint8ClampedArray(stage.buf32.buffer, stage.buf32.byteOffset, stage.buf32.byteLength));
            offCtx.putImageData(offImg, 0, 0);
            displayCtx.clearRect(0, 0, canvas.width, canvas.height);
            displayCtx.imageSmoothingEnabled = false;
            displayCtx.drawImage(offCanvas, 0, 0, aw, ah, 0, 0, canvas.width, canvas.height);
        }
        dirty = false;
    };
    const needsLoop = () => false; // FORK: sin loop de tiempo real
    const schedule = () => {}; // FORK: no agenda frames; el render lo dispara setPose/render
    const tick = () => {}; // FORK: loop eliminado; pose seekable via setPose + render
    let ownedTabIndex = false;
    const addedCanvasClass = !canvas.classList.contains("ply2d-canvas");
    if (addedCanvasClass)
        canvas.classList.add("ply2d-canvas");
    const syncDataAttrs = () => {
        const ix = resolveInteraction(opts.interactive);
        canvas.dataset.interactive = ix.drag ? "true" : "false";
        canvas.dataset.dragging = dragging ? "true" : "false";
        if (ix.keyboard) {
            if (!canvas.hasAttribute("tabindex")) {
                canvas.setAttribute("tabindex", "0");
                ownedTabIndex = true;
            }
        }
        else if (ownedTabIndex) {
            canvas.removeAttribute("tabindex");
            ownedTabIndex = false;
        }
    };
    const onPointerDown = (e) => {
        const ix = resolveInteraction(opts.interactive);
        if (!ix.drag || e.button !== 0)
            return;
        dragging = true;
        pointerId = e.pointerId;
        lastClientX = e.clientX;
        lastClientY = e.clientY;
        dragDist = 0;
        yawVel = 0;
        canvas.setPointerCapture?.(pointerId);
        syncDataAttrs();
        schedule();
    };
    const onPointerMove = (e) => {
        const rect = canvas.getBoundingClientRect();
        if (rect.width > 0 && rect.height > 0) {
            hoverX = clamp(((e.clientX - rect.left) / rect.width) * 2 - 1, -1, 1);
            hoverY = clamp(((e.clientY - rect.top) / rect.height) * 2 - 1, -1, 1);
            hovering = true;
        }
        if (dragging && e.pointerId === pointerId) {
            const dx = e.clientX - lastClientX;
            const dy = e.clientY - lastClientY;
            lastClientX = e.clientX;
            lastClientY = e.clientY;
            dragDist += Math.hypot(dx, dy);
            const dYaw = dx * 0.012;
            yaw = wrapAngle(yaw + dYaw);
            yawVel = clamp(dYaw * 48, -12, 12);
            pitch = clamp(pitch + dy * 0.006, -0.55, 0.55);
            dirty = true;
        }
        schedule();
    };
    const onPointerUp = (e) => {
        const ix = resolveInteraction(opts.interactive);
        const isClickRelease = e.type === "pointerup" && e.button === 0;
        if (dragging && e.pointerId === pointerId) {
            dragging = false;
            canvas.releasePointerCapture?.(pointerId);
            syncDataAttrs();
            if (isClickRelease && dragDist < 5 && ix.shatter && !isReduced())
                spreadVel = 14;
            schedule();
        }
        else if (!ix.drag && isClickRelease && ix.shatter && !isReduced()) {
            spreadVel = 14;
            schedule();
        }
    };
    const onPointerLeave = () => {
        hovering = false;
        schedule();
    };
    const onKeyDown = (e) => {
        const ix = resolveInteraction(opts.interactive);
        if (!ix.keyboard)
            return;
        if (e.key === "ArrowLeft") {
            yaw = wrapAngle(yaw - 0.25);
            dirty = true;
            e.preventDefault();
        }
        else if (e.key === "ArrowRight") {
            yaw = wrapAngle(yaw + 0.25);
            dirty = true;
            e.preventDefault();
        }
        else if (e.key === "ArrowUp") {
            pitch = clamp(pitch - 0.12, -0.55, 0.55);
            dirty = true;
            e.preventDefault();
        }
        else if (e.key === "ArrowDown") {
            pitch = clamp(pitch + 0.12, -0.55, 0.55);
            dirty = true;
            e.preventDefault();
        }
        else if ((e.key === "r" || e.key === "R") && !e.metaKey && !e.ctrlKey && !e.altKey) {
            yaw = initial.yaw ?? 0.55;
            pitch = initial.pitch ?? 0;
            roll = initial.roll ?? 0;
            yawVel = 0;
            tiltPitch = 0;
            tiltRoll = 0;
            spreadOffset = 0;
            spreadVel = 0;
            dirty = true;
        }
        if (dirty)
            schedule();
    };
    canvas.addEventListener("pointerdown", onPointerDown);
    canvas.addEventListener("pointermove", onPointerMove);
    canvas.addEventListener("pointerup", onPointerUp);
    canvas.addEventListener("pointercancel", onPointerUp);
    canvas.addEventListener("pointerleave", onPointerLeave);
    canvas.addEventListener("keydown", onKeyDown);
    let io = null;
    if ((opts.pauseOffscreen ?? true) && typeof globalThis.IntersectionObserver === "function") {
        io = new globalThis.IntersectionObserver((entries) => {
            inView = entries.some((en) => en.isIntersecting);
            if (inView)
                schedule();
        });
        io.observe(canvas);
    }
    syncDataAttrs();
    render();
    schedule();
    return {
        get stage() { return stage; },
        setVolume(next) {
            volume = next;
            dirty = true;
            render();
            schedule();
        },
        setPose(pose) {
            if (pose.yaw !== undefined) {
                yaw = pose.yaw;
                emittedYaw = yaw;
            }
            if (pose.pitch !== undefined) {
                pitch = pose.pitch;
                emittedPitch = pitch;
            }
            if (pose.roll !== undefined) {
                roll = pose.roll;
                emittedRoll = roll;
            }
            dirty = true;
            render();
        },
        getPose() {
            return { yaw, pitch, roll };
        },
        update(next) {
            opts = { ...opts, ...next };
            if (next.volume !== undefined)
                volume = next.volume ?? null;
            if (next.yaw !== undefined) {
                yaw = next.yaw;
                emittedYaw = yaw;
            }
            if (next.pitch !== undefined) {
                pitch = next.pitch;
                emittedPitch = pitch;
            }
            if (next.roll !== undefined) {
                roll = next.roll;
                emittedRoll = roll;
            }
            if (next.lightDir)
                lightDir = [...next.lightDir];
            syncDataAttrs();
            dirty = true;
            render();
            schedule();
        },
        explode(strength = 14) {
            if (isReduced())
                return;
            spreadVel = strength;
            schedule();
        },
        reset() {
            yaw = initial.yaw ?? 0.55;
            pitch = initial.pitch ?? 0;
            roll = initial.roll ?? 0;
            emittedYaw = yaw;
            emittedPitch = pitch;
            emittedRoll = roll;
            yawVel = 0;
            tiltPitch = 0;
            tiltRoll = 0;
            spreadOffset = 0;
            spreadVel = 0;
            dirty = true;
            render();
        },
        render,
        toDataURL(type = "image/png") {
            return canvas.toDataURL(type);
        },
        destroy() {
            destroyed = true;
            io?.disconnect();
            canvas.removeEventListener("pointerdown", onPointerDown);
            canvas.removeEventListener("pointermove", onPointerMove);
            canvas.removeEventListener("pointerup", onPointerUp);
            canvas.removeEventListener("pointercancel", onPointerUp);
            canvas.removeEventListener("pointerleave", onPointerLeave);
            canvas.removeEventListener("keydown", onKeyDown);
            delete canvas.dataset.interactive;
            delete canvas.dataset.dragging;
            if (ownedTabIndex) {
                canvas.removeAttribute("tabindex");
                ownedTabIndex = false;
            }
            if (addedCanvasClass)
                canvas.classList.remove("ply2d-canvas");
        },
    };
}
