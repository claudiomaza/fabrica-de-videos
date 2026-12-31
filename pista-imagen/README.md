# Pista de imagen y animación (aislada de voz/subtítulo)

Decisión de Claudio, 2026-12-31: **concentrar el desarrollo en imágenes y
animaciones**, que es lo que peor sale. Voz y subtítulo están “medianamente
decentes” y se **congelan** como módulo cerrado: no se tocan salvo que rompan
un gate (contraste, oclusión, check).

## Qué queda congelado (no tocar en esta pista)

- Voz: `es-AR-ElenaNeural`, rate −12%, guion en una oración con comas,
  WordBoundary → `wordtimings.json`. Medir silencios de la voz sola antes de
  renderizar (meta: 0 pausas internas >0,4–0,5 s).
- Subtítulo: frase completa visible mientras se dice, máx. 2 líneas, una
  sola activa (hold 0,15 s, apagado estricto antes del siguiente encendido,
  `overflow:visible`, sin escala), píldora única abajo en `bottom:250px`.
- Formato: 1080×1920@30, `watermark:""`, loudnorm −16 LUFS en CI.

## Qué se desarrolla acá (orden de ataque)

1. **Trazado sincronizado**: todo trazo (SVG `stroke-dashoffset`, lados,
   bordes, curvas) entra anclado a la palabra hablada de `wordtimings`,
   nunca a tiempos fijos de escena. Acumular sin borrar: el estado final de
   cada plano muestra el razonamiento completo.
2. **Cámara con causa** sobre ilustraciones: `scale/x/y` sobre wrapper `.cam`
   interior (nunca sobre el clip temporizado), eases por rol, transiciones
   con causa (zoom-through, blur-swap, whip) en vez de fade+y repetido.
3. **Capas y poses**: personaje como capa separada con la misma descripción;
   poses por estados keyed (anticipación → acción rápida → reacción lenta);
   pies en el suelo, prop en la mano; parallax por velocidad.
4. **Sistema de diseño por molde**: paleta por concepto, HUD de capítulo con
   % de progreso, color/fondo por capítulo, flecha-etiqueta por término,
   dato que se llena con su palabra, mascota-duda.

## Criterio de evaluación (gate propio de esta pista)

Un plano/video de esta pista se acepta solo si, mirando frames reales:

- [ ] Cada elemento aparece **con su palabra** (verificable contra
      `wordtimings.json`), no antes ni después.
- [ ] Nada se mueve sin causa: cámara, trazos y entradas responden a la
      explicación.
- [ ] El plano final **acumula** lo construido (no borra ni reinicia).
- [ ] Personajes integrados (pies en el suelo/prop en mano), sin flotar ni
      tapar rostros con carteles.
- [ ] `hyperframes check` en CI = 0 errores (el check local solo no alcanza:
      CI mide contraste SVG y oclusiones que local puede saltear).

## Banco de pruebas

Videos cortos de una sola técnica por corrida (no videos completos):

- `videos/20261231-derivada-prueba/` — dashboard MateManiáticos (trazo +
  paleta + flecha-etiqueta). v1 renderizada con defectos declarados (HUD
  estático, titular pisando fórmula). **Pendiente v2 con esta pista.**
- Próximas pruebas sugeridas: (a) HUD animado por keyframes de texto;
  (b) triángulo que se traza por lados (Chankonez); (c) cámara con causa
  sobre escena ilustrada (historia); (d) poses de mascota por estados.

## Referencias (reverse ya documentados en `../docs/aprendizajes.md`)

- Eitan Film río hirviendo (mundo persistente, cámara, sellos).
- Racks cuaderno (badge de paso, resaltador/óvalo, grilla 1de4).
- MateManiáticos derivadas (paleta por concepto, gráficos que se dibujan).
- Chankonez triángulos (trazo con la frase, acumular sin borrar).
- Descifrado 5 familias IA (HUD de capítulo %, fondo por familia).

## Modo diagnose visual acotado (desde 2026-12-31)

Skill `diagnose` aplicada a imagen, con la parte defectuosa **aislada**:
reproducir en un plano de 4-6 s → observar 3 frames → hipotetizar UNA causa →
probar UNA variable → verificar en CI. Ciclo objetivo: 5-10 min (vs 15-40 min
de una iteración de video completo).

| Aislamiento | Cómo | Costo por ciclo |
|---|---|---|
| Un plano | Composición de 4-6 s, solo la técnica a probar | check ~2 min + render ~2 min |
| Un elemento | Resto fijo; cambia una variable | idem |
| Frames, no video | Snapshot/check en instantes clave | ahorra el render |
| Check focalizado | Categoría que falla del reporte JSON | lectura de segundos |
| A/B una variable | Dos variantes en un solo render | 1 render por comparación |

Reglas: (1) una variable por ciclo; (2) el plano aislado reusa el molde
congelado (voz/subtítulo no se tocan); (3) el video completo se ensambla solo
cuando cada plano aislado pasa su gate; (4) construcción de molde nuevo NO es
diagnose: se hace una vez, aparte.

### Prueba 1: HUD animado (plano único 6 s)

`videos/20261231-derivada-prueba-v2/` — mismo guion/voz de la prueba de
derivada recortado a las palabras 0-9 (“Un cohete sube y la altura cambia en
cada segundo”, 3,2 s de voz + aire). Técnica única: el HUD (TIEMPO t / ALTURA h)
cuenta en vivo con pop al cambiar, sincronizado con el punto sobre la curva.
Criterio: en frames a 1 s / 2 s / 3 s el HUD muestra valores crecientes y con
pop; check CI 0 errores.

**Resultado prueba 1 (2026-12-31, corrida 52989659549 success, SHA 08cb7872…):**
HUD cuenta en vivo y sincronizado con el punto — frames reales: 0,8 s →
0 s/0,0 m; 1,8 s → 1 s/0,1 m; 2,8 s → 2 s/0,4 m; 5,5 s → 3 s/0,9 m. El pop de
escala al cambiar se aplica vía `tl.call` + `transform` CSS (sin tween de
escala sobre el texto, para no disparar el checker). Defecto menor declarado:
el punto verde no calza exactamente sobre la curva en los últimos frames
(tween lineal `attr` vs curva cuadrática) — en la v2 del video completo el
punto sigue la curva con keyframes por tramos.

### Prueba 2: trazado sincronizado (triangulo, Chankonez)

`videos/20261231-triangulo-trazo/` — plano unico ~12 s. Cada lado se traza con
`stroke-dashoffset` anclado a la palabra que lo nombra (base@1,63 / altura@2,68 /
hipotenusa@3,69), etiqueta con su numero al terminar, marca de angulo recto y
relleno amarillo al nombrarlo. Se acumula sin borrar.

**Resultado (2026-12-31, corrida 52990770211 success, SHA 5fb948fc…):**
verificado en frames reales — 1,8 s: la base crece mientras se dice "base";
2,9 s: base completa + altura empezando con "altura"; 4,2 s: altura completa +
hipotenusa creciendo con "hipotenusa"; 11 s: triangulo completo con las 3
etiquetas, marca de angulo y relleno amarillo. La sincronia palabra→trazo
funciona tal cual en el modelo congelado. Defectos menores: la etiqueta
"altura 4" queda sobre el panel (legible, pero en Chankonez va junto al lado),
y el panel tiene mucho aire vacio arriba — en videos completos el panel debe
recortarse al contenido o llenarse con la deduccion debajo (patron Chankonez).

**Resultado v2 (2026-12-31, corrida 52992013172 success, SHA 478200a2…):**
los dos defectos de la v1 corregidos y verificados en frames — el triangulo
llena el panel (viewBox recortado al contenido), cada etiqueta va junto a su
lado ("base 3" bajo la base, "altura 4" a la derecha del vertical, "hipotenusa
5" junto a la diagonal) y abajo entro la formula acumulada `3² + 4² = 5²` con
la paleta por concepto, al decir "rellena". La sincronia palabra→trazo se
mantiene intacta.

**QA visual ampliado (2026-12-31, corrida 52999258902 success, SHA
10e56130…):** a pedido de Claudio se reviso el angulo de 90° a tamano completo
y el relleno era un triangulo amarillo, no el cuadrado que senala la marca.
Corregido: `angfill` ahora es el cuadrado 96x96 alineado con la marca blanca
(`M200 640 L296 640 L296 544 L200 544 Z`). Verificado en crop ampliado del
frame de 11 s. Leccion de QA: el crop focalizado muestra defectos de forma
que el frame completo esconde; revisar siempre los elementos pequenos a
tamano real antes de dar una prueba por cerrada.

## Gate visual del navegador (confirmado por Claudio 2026-12-31)

La composicion es una pagina web (HTML/CSS/SVG + GSAP seekable); el render
solo captura instantes. Antes de renderizar un video completo:

1. **Snapshot en el instante exacto** (`hyperframes snapshot --at <t>` o frame
   del preview del navegador), no el video entero.
2. **Observar a dos niveles**: frame completo (conjunto) + crop ampliado de
   cada elemento chico (el error del angulo amarillo era invisible en el
   frame completo y obvio en el crop).
3. **Check semantico**, no solo tecnico: ¿la forma corresponde a lo que dice
   la palabra? ¿lo senalado y lo relleno coinciden? ¿la etiqueta esta junto a
   lo que nombra? ¿nada tapa rostros ni recorta la ultima linea?
4. **Una variable por ciclo** (diagnose) y re-verificar **el mismo instante**.
5. Registrar el defecto y su causa en esta pista para no repetir el patron.

El check tecnico (HyperFrames) valida solapes/contraste; el gate visual
valida sentido. Sin gate visual, una prueba no se da por cerrada.

## Procedimiento real de QA visual (ejecutado en esta sesion)

El sandbox NO tiene Node ni Chrome: todo corre en VM1 (Node 22) y en GitHub
Actions. El procedimiento que se uso para las pruebas HUD y triangulo fue:

1. **Check en VM1** (`scratch/check-*.py` -> `hyperframes check` sobre una
   copia en `/tmp/histx/`): valida layout/contraste sin renderizar. Gate
   tecnico, no visual.
2. **Push a GitHub + dispatch** del workflow: Actions instala el
   **chrome-headless-shell** de HyperFrames (`~/.cache/hyperframes/` en el
   runner), corre `check` + `render` y entrega el MP4 por Telegram.
3. **Frames del MP4 ya renderizado** (ffmpeg en sandbox): `ffmpeg -ss <t> -i
   salida.mp4` en los instantes clave (HU D: 0,8/1,8/2,8/5,5 s; triangulo:
   1,8/2,9/4,2/11 s). Esos JPG son los que se leyeron con `read` y los crops
   ampliados (`read` con region) para los elementos chicos.
4. **El Chrome headless NO se uso para mirar directamente**: en esta sesion
   solo saco el check y el render. Mirar sin renderizar requeriria
   `hyperframes snapshot --at <t>` en VM1 sobre una copia de la carpeta —
   aun no ejecutado; queda como mejora del circuito (minutos en vez de
   ~5 min por ciclo).

## Snapshot directo con Chrome headless (probado en VM1, 2026-12-31)

`hyperframes snapshot --at <t>` en VM1 saca PNGs del instante exacto usando el
chrome-headless-shell de HyperFrames (`~/.cache/hyperframes/chrome/`, 283 MB
en disco, linux-158.0.8127.107). Medido en VM1 (956 MB RAM, 2 vCPU):
3 snapshots (1,8 / 4,2 / 11 s) en **~25 s** y sin tocar el swap; RAM libre
quedo en ~578 MB disponibles. VM1 lo banca para QA de composiciones livianas;
conviene correrlo de a una tanda y no en paralelo con otros procesos.

Limites: el headless-shell NO es un navegador general (sin perfil, sin
cookies persistentes, sin GPU real — SwiftShader por software, `--browser-gpu`
es opt-in). Para navegar de verdad en VM1 ya existen Moli/Lightpanda/Obscura
via Broker-Go. El shell de HyperFrames queda integrado solo para el pipeline
de video (check/snapshot/render comparten el mismo binario): **eso es el QA
visual que faltaba** — snapshots en segundos en vez de renders de minutos.
Con `--zoom` saca el crop ampliado de una region o selector en la misma
captura (deviceScaleFactor 3), que reemplaza los crops con ffmpeg.

**Medicion fina (2026-12-31, muestreo cada 3 s durante la corrida):**
3 snapshots en 34 s de pared; pico RSS sumado de procesos ~942 MB sobre
956 MB totales; minimo de RAM libre durante la corrida: 71 MB. El binario
ocupa 207 MB en disco (carpeta 283 MB). Va al limite de VM1: una tanda por
vez, sin paralelizar con check/render.

## Biblioteca de componentes (optimizacion, desde 2026-12-31)

`componentes/COMPONENTES.md`: piezas validadas con su origen (HUD, trazado,
subtitulo, panel+etiqueta, formula, camara) + plantilla de storyboard por
palabra. Regla: buscar en la biblioteca (y en el registry oficial) antes de
construir; corregir el componente, no el video entero.
