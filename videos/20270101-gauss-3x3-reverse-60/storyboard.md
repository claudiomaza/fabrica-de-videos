# Storyboard — Gauss 3x3 reverse

Fuente de verdad: `storyboard.json` (7 planos P0-P6 con guion_instruccion, voz_esperada, elementos con pos en px 720x1280 y entra_con_palabra). Verificar aritmetica del original: F2=[0,1,-1,-1], F3=[0,1,2,8]->[0,0,3,9]; solucion x=1,y=2,z=3 (recalculada, coincide).

## v1 auditada (2027-01-01)
Render 53160209119 success HEAD d84cfc2. MP4 38,4 s, 720x1280 h264+aac, 3.238.244 bytes, -15,94 LUFS TP -2,90, SHA-256 7b4a5841. VoZ por planos medida (7 escenas, 102 palabras; silencios solo entre escenas 0,63-0,71s).
Defectos v1 (frames reales): (1) badge PASO 2 pisado por la card ec0 (ec0 top:240 vs badge top:285) — en f-11 se lee sobrepuesto; el check no lo marco porque la card entra con opacity pero el solape existe. Fix: ec cards a top 320/420/520 o badge a 285 sin card encima: mover ec0-2 a partir de 330. (2) Marco del pivote en f-17 encierra F2/F3 col1-2 (posicion izquierda equivocada: left:118 cubre 2 celdas) en vez del 1 de F1; fix: left sobre col1 fila1 y caja ceros en col1 filas2-3. (3) Cards op solapan entre si ~10px (F2 card top:805 con alto ~110 pisa F3 en 895): espaciado 805/905 con alto 88.
Leccion: el check valida solape de TEXTO; un badge pisado por una card CON texto dentro sigue siendo solape si las cajas se cruzan — auditar solapes VISIBLES en frames aunque el check de verde.
