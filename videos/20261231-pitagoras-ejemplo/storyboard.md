# Ejemplo de aplicacion del metodo (biblioteca de componentes)

Tecnicas reutilizadas (no inventadas): trazado sincronizado (triangulo v3) +
HUD que cuenta (derivada v2). Voz existente scratch/tri1 (misma frase).

| Palabra | Instante | Elemento | Forma | Etiqueta junto a |
|---|---|---|---|---|
| base (1,627) | 1,63 | trazo base celeste | linea 420px | "base 3" bajo la base |
| tres (1,996) | 2,00 | HUD pasa a 1 s | texto con pop | celda TIEMPO |
| altura (2,678) | 2,68 | trazo altura verde | linea 400px | "altura 4" a la derecha |
| hipotenusa (3,686) | 3,69 | trazo hipotenusa violeta | linea 580px | "hipotenusa 5" junto a la diagonal |
| angulo (8,800) | 8,80 | marca 90 grados | escuadra blanca | esquina |
| rellena (9,809) | 9,81 | cuadrado amarillo + formula | cuadrado 96x96 | esquina / abajo |
| (cada segundo) | 0/1/2/3... | HUD_SEG cuenta con pop | texto | celda SEGUNDO |

## QA visual (snapshot VM1, 3 instantes en 33 s)

- 2,2 s: base trazandose con su palabra; HUD_SEG=2 con pop; etiqueta junto al lado. OK.
- 4,2 s: altura completa + hipotenusa creciendo con su palabra; acumula sin borrar. OK.
- 11 s: triangulo completo, cuadrado amarillo alineado con la marca blanca,
  formula acumulada abajo. OK.
- Defecto menor: HUD_SEG llega solo a 5 (pasos cargados 0-5); para videos
  largos se genera desde wordtimings (un paso por segundo de voz).
