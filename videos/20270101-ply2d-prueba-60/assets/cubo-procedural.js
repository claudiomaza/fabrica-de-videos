export function buildCubito(P){
  const vols = {};
  // cubo 12x12x12 con borde luminoso: caja principal azul, cara frontal +Z con "1" blanco
  let b = P.createVolume(12,12,12)
    .fillBox(0,0,0, 11,11,11, [21,101,184])
    .fillBox(0,0,11, 11,11,11, [42,140,230]);
  // numero "1" en la cara frontal (z=11): columna x=5..6, y=3..8 (en pixeles de arte)
  for (let y=3;y<=8;y++){ for (const x of [5,6]) b = b.fillBox(x,y,11, x,y,11, [255,255,255]); }
  b = b.fillBox(4,3,11, 4,3,11, [255,255,255]);
  return b.bevel(1).build({ normals: true });
}
