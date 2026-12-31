# Storyboard - prueba Sculta+BoneDry (aislada)

Tecnica unica: GLB animado externo (Sculta modela, BoneDry anima) servido
en Three.js seekable dentro de HyperFrames.

| Instante | Elemento | Forma correcta |
|---|---|---|
| 0,0 s | brazo extendido horizontal, garra a la derecha | mesh rigido, base cilindrica |
| ~2,0 s | hombro levanta, codo flexiona, garra se orienta | clip "saludo" 4 s evaluado en t |
| 4,0 s | brazo levantado, cadena anterior visible | clip en pose final |

Gate: snapshot QA en Actions en 0 / 2,0 / 3,9 s (sin VM1) + auditoria del
MP4 renderizado (sheet) antes de dar por cerrada la prueba.
