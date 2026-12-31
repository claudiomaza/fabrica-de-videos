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
