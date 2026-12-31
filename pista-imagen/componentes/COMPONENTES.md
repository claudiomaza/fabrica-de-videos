# Biblioteca de componentes validados (pista imagen)

Piezas reutilizables probadas en videos reales. Regla ponytail: antes de
construir un plano nuevo, buscar aca (y en el registry oficial de
HyperFrames); solo se inventa lo que no existe.

| Componente | Estado | Origen probado |
|---|---|---|
| HUD que cuenta (TIEMPO/ALTURA con pop) | OK | derivada-prueba-v2 (corrida 52989659549) |
| Trazado sincronizado (stroke-dashoffset por palabra) | OK | triangulo-trazo v3 (52999258902) |
| Subtitulo accesible (frase <=2 lineas, una activa) | OK (congelado) | molde v9 scrcpy |
| Panel + etiqueta de lado | OK | triangulo-trazo |
| Formula acumulada con paleta por concepto | OK | triangulo-trazo |
| Camara con causa (.cam wrapper) | OK | historia v7 |
| Mascota con poses keyed | Pendiente de aislar | — |
| HUD de capitulo con % | Pendiente de aislar | — (patron Descifrado) |
| Flecha-etiqueta por termino | Parcial | derivada v1 (defectos declarados) |

## Como se usa un componente

1. Copiar el bloque desde el ejemplo indicado (no reescribir de cero).
2. Ajustar SOLO parametros: textos, numeros, tiempos (desde wordtimings),
   colores de la paleta por concepto.
3. Snapshot en el instante clave + crop del elemento chico (gate visual).
4. Si el componente falla, corregir EL COMPONENTE y re-probar aca antes de
   seguir con el video completo.

## Storyboard por palabra (plantilla)

Antes de codificar un plano, completar esta tabla:

| Palabra | Instante | Elemento que entra | Forma correcta | Etiqueta junto a |
|---|---|---|---|---|
| … | seg (wordtimings) | trazo/etiqueta/HUD/dato | que figura es | donde va |

Reglas: una idea por plano; el elemento entra CON su palabra; acumula sin
borrar; ningun texto sobre rostros ni en la franja del subtitulo.
