# libs — librerias adoptadas por la fabrica (fuente canonica unica)
Cada video vendoriza en su `assets/` una copia de la version que usa (para que el render en Actions no dependa de red). Esta carpeta es la fuente de verdad: si un video necesita una libreria, se copia desde aca y se registra la version en su storyboard.json.

- `rough-notation/` — rough-notation 0.5.1 (MIT), `rough-notation.min.js` 10781 B. Uso seekable: annotate({animate:false}) + show() sincrónico; animar los <path> con GSAP (nunca animate:true). Adoptado en Gauss v19b.
- `ply2d-fork/` — fork minimo seekable de ply2d 0.1.1 (MIT): controller sin loop de tiempo real (needsLoop/schedule/tick inertes, sin requestAnimationFrame). La pose entra por setPose()+render() desde un proxy GSAP. Apto como tecnica para un futuro molde sprite-stacking; limites en docs/aprendizajes.md.
- `techniques/morph-propio.md` — receta de morph de celda como funcion de t (sin JS vendorizado).
