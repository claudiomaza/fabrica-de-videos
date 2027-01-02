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
