# Kola — preparación reverse (2027-01-02)

Referencia: FB reel `2590671458109769` (share `r/1EhVktsqE5`), 720×1280@30 AV1,
64,8 s, 1944 frames, 3,6 MB, SHA-256 `d88f024a…`, −14,17 LUFS. Original
persistido en `referencia/original-fb2590671458109769.mp4` (no commiteado).

**Tema:** el pozo superprofundo de Kola (1970, Rusia) — 12 262 m, grietas con
agua, 200 °C, apenas un tercio hacia el manto; cierre con el "Geonauta".

## Qué es el molde

Ilustración vectorial 2D con cámara que **desciende por capas**: no es pizarra
ni mundo 3D. Molde nuevo → builder propio pendiente (mismo contrato mapa→HTML).
La lectura es la frase central estilo Motivamente (palabra activa en blanco,
resto gris), **sin píldora duplicada**; en el cierre, la palabra clave va
encerrada con caja (rough-notation, técnica ya adoptada).

## Cortes medidos (diff entre frames, miniatura 90×160)

64,8 s con deriva continua (diff <10) y **5 cortes duros**:
10,40 s (38,5) · 26,10 s (26,8) · 34,00 s (24,9) · 37,07 s (30,1) · 42,97 s (36,4).
La animación vive **dentro** del plano (descenso de cámara, broca que gira,
serpentina del horno, arcos del sensor), igual que en el Gauss original.

## Secuencia (7 planos, ver `mapa_v4.planos`)

1. Broca entre columnas de roca, descenso continuo — apertura/pregunta.
2. Torre + caseta + bandera en superficie; el varillaje baja por las capas.
3. Sensor inclinado; la grieta se ilumina en cian.
4. Analogía del horno: 200 °C.
5. La broca entre rocas; llega a los 12 262 m.
6. Corte de capas: regla de profundidad + Everest invertido.
7. CORTEZA / MANTO + el Geonauta de pie sobre el manto (cierre).

## Componentes a construir (declarados en el mapa)

perforadora (SVG) · torre con celosía/bandera · columnas de roca con grano ·
horno-analogía · corte transversal de capas · Everest invertido · Geonauta ·
sensor con arcos · grieta luminosa cian.

## Pendiente antes de construir (gate de la skill)

guion **propio** revisado con Claudio → voz por planos + `wordtimings` →
builder del molde historia-2D → snapshot QA por beats + diff temporal →
render solo vía Actions → Telegram. **Nada de esto se hizo todavía**: esta
carpeta es la preparación (descarga + medición + mapa declarativo).

Nota de entorno: se intentó instalar faster-whisper para transcribir; el
sandbox llegó al límite de 400 MB (quedó en 283 MB tras limpiar cachés y
paquetes pesados). Los textos se leyeron desde frames quemados (evidencia en
`referencia/textos-leidos.json`); la voz de la clonación será propia.

## Construcción v1 (2027-01-02, pedido de Claudio)
- Guion propio en 8 escenas (voz por planos: Elena/Catalina/Dalia/Camila, gaps 1,3 s,
  161 palabras; silencios solo entre escenas). Secuencia del original: pregunta ->
  muestras -> agua en grietas -> 200 °C -> 12 262 m -> manto -> Geonauta.
- Builder propio del molde historia-2D (`videos/<slug>/build-kola.py` en VM1; copia en
  scratch del sandbox solo como staging): lee el mapa + `wordtimings.json`, deriva
  ventanas y anclas por palabra, falla si la palabra no está en la voz.
- Planos: P1 broca entre columnas (descenso de cámara) · P2 torre+caseta+bandera con
  varillaje que baja · P3 sensor inclinado + grieta cian que se dibuja · P4 horno con
  serpentina y display 200 °C · P5 broca con rótulo 12 262 m · P6 corte de capas +
  Everest invertido · P8 cierre GEONAUTA (el P7 original quedó absorbido por el cierre).
- Lectura: frase central por escena con karaoke por palabra (activa blanca, resto gris);
  sin píldora abajo.
- Estado: snapshot QA en beats -> render a Telegram (gate: frames mirados).
