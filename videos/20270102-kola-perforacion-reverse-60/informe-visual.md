# Informe visual por plano — gate capa 3 (obligatorio antes de renderizar)
Formato por plano: PASS/FAIL con frame de evidencia comparado contra el original.
## v5 (registro, ANTES del gate)
- P1 broca: FAIL — estática (solo deriva de cámara 50px), verbo "bajar/girar" sin ejecutar. Evidencia: frames v5 snapshot (qa-v5-registro).
- P6 broca final: FAIL — idem anterior.
- Resto de planos v5: sin declaración de acción (capa 1 FAIL x9 en auditoria v5).
## v6 con gate (pendiente de snapshot)
- P1/P6: broca baja 80px y gira 180° sobre su eje durante su escena (declarado en storyboard + implementado en JS). Verificar con 2 instantes por plano.
- P4/P5: dibujo/encendido por strokeDashoffset (ya implementados desde v4/v5).
- Pendiente: snapshot 2 instantes/plano -> auditoria-visual.py (capa 2) -> este informe actualizado -> render.

## v6 con gate — verificación (2027-01-02)
- Capa 1 (declaración): PASS x9. El builder frena sin acción declarada.
- Capa 2a (movimiento medible): P1 bajar PASS (diff 8,6% zona protagonista, 13,3% caja broca) con vaivén de taladro ±6px/1,2° + descenso 80px — la broca ya no está estática ni tumbada (frames 0,5s vs 2,2s verificados visualmente). P6 bajar PASS (8,8% / 13,7%). P2/P3/P7/P8/P9 son verbos "aparecer" (sin medición 2a por diseño); P4/P5 son trazo (strokeDashoffset ya implementado desde v4).
- Capa 2b (congruencia): beats en storyboard (sensor 10,03 · grieta 14,25 · serpentina 19,8 · regla 24,65 · everest 26,56 · geonauta 35,24). Frame 24,2s (antes del beat 24,65): regla aún no entró — correcto.
- Capa 3 (este informe): PASS visual en P1/P6 contra el original (broca cónica vertical entre paredes, luz cálida abajo, descenso visible). Ambiente por plano ya verificado en v5.
- Render: SOLO tras este PASS (regla del gate).
