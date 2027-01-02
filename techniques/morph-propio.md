# Morph propio (tecnica seekable, familia rough-notation)
Recreacion de la tecnica torph SIN libreria (torph descartado: WAAPI+setTimeout, no seekable; v20).
- Cada celda que cambia lleva dos <span> apilados (viejo/nuevo), viejo sale (opacity 1->0, y 0->-12, scale 1->0.92, blur 0->3px) y nuevo entra (opacity 0->1, y 12->0, scale 1.08->1, blur 3->0px), 0.45 s power2.out en el instante ancla declarado.
- Declarado ANTES del codigo en el storyboard (mapa_v4.morph_propio_v21 del Gauss). El pop previo de la celda se reemplaza, no se duplica.
- Prueba: Gauss v21 snapshot 53220424906 (frames 24.95/25.05/25.4 s: intermedio fijable por t).
- Consumo en un molde: copiar la receta al builder del molde; no hay JS que vendorizar.
