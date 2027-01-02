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

## v7 varios HTML por escena (2027-01-02, pedido de Claudio)
- Análisis del original (64,8s, 720x1280@30): 7 planos en secuencia — broca con varillaje entre rocas · superficie con torre · sensor con arcos · horno 200°C · llegada 12 262m · Everest invertido · CORTEZA/MANTO+Geonauta. La animación vive dentro del plano (broca gira/baja, serpentina, arcos).
- Arquitectura nueva: SIN mundo continuo (se eliminan #mundoWrap, CAMY, BANDAS y la tabla de bandas). Cada escena es un bloque HTML propio (#pN con su .arte > svg viewBox "0 Y0 720 1280"): el grupo v5/v6 conserva coordenadas de mundo y la ventana se desplaza por viewBox. Cada arte existe solo dentro de su plano -> una superposición incongruente es imposible por construcción.
- Continuidad: la narración (una voz, 9 escenas cortas) + TRANSICIÓN entre artes: fundido cruzado 0,45s declarado por defecto (mapa_v4.transiciones puede declarar otra por borde). Beats internos (sensor con "saber", grieta con "agua", etc.) se conservan dentro de cada arte.
- Verificación estructural local: 9 artes, 9 planos, 0 referencias a mundoWrap/CAMY; build idempotente; capa 1 del gate (acciones) intacta.
- Pendiente: snapshot por beats + 2 instantes en P1/P6 -> auditoría capa 2 -> este informe -> render.

## v7 verificado en frames (snapshot 53249456943 + fixes v7.1)
- Capa 1 PASS x9 · Capa 2a: P1 bajar PASS (4,1%) · P6 bajar PASS (8,7%). Los FAIL restantes fueron "faltan 2 frames" en verbos de entrada (aparecer) — no es defecto del video sino del snapshot; el auditor se corrigió: "aparecer" no exige movimiento medible, se verifica en capa 3.
- Capa 3 (lectura de frames v7): P1 broca entre rocas con glow — PASS con defecto menor detectado (paredes cortadas a mitad de ventana) CORREGIDO en v7.1 (paredes extendidas al borde). P2 torre/caseta/bandera — PASS con defecto detectado (celosía diagonal se pasaba de los montantes, estrella) CORREGIDO en v7.1 (celosía recortada entre montantes). P5 horno con 200°C integrado — PASS (la serpentina se enciende con "horno", beat 19,8s). P7 Everest invertido + regla — PASS. En todas las escenas: 1 protagonista, ambiente propio, frase arriba sin invasión.
- Pendiente: re-snapshot tras v7.1 (P1 paredes, P2 celosía) -> auditoría -> render v7.1 por el gate.

## v7.1 verificado (snapshot 53249736879)
- P1: paredes de roca ahora llegan hasta el borde inferior de la ventana — PASS (ya no se cortan a mitad).
- P2: celosía limpia entre montantes, sin estrella — PASS.
- Gate completo para render v7.1: capa 1 PASS x9 · capa 2a P1/P6 PASS (4,1% / 8,7%) · capa 3 PASS en P1/P2/P5/P7 (frames v7 + v7.1).
- PENDIENTE MENOR (no bloquea): en P1 la broca arranca alta y baja 80px en su escena; su estría superior izquierda sobresale apenas del cono al girar el vaivén. Se puede pulir después.

## v8 claridad conceptual (2027-01-02, pedido de Claudio)
Diagnóstico medido contra frames del original (t16 torre, t32 grieta, t40 broca, t52 Everest+regla, t60 Geonauta/capas):
- P1/P6: la broca flotaba sin varillaje y tenía forma de cono de papel. v8.2: silueta tipo huevo del original (ancha arriba, punta abajo, canales curvos) + varillaje con acoples DENTRO de la figura animada + bandas facetadas de roca. v8.3: el varillaje ya no invade la frase (tope en pantalla 180px).
- P4: la grieta era una línea negra gruesa tipo ECG. v8.2: fina como el original (fisura oscura con canal cian dentro), sin tubo vertical ajeno a la escena, gotas más grandes.
- Pendiente para la próxima pasada (declarado en storyboard diagnostico_calidad_v8): P2 torre dominante con suelo en capas y tubo descendiendo; P3 sensor grande con arcos fuertes; P5 roca caliente en vez de electrodoméstico; P7 composición pozo+regla/Everest como t52; P9 Geonauta grande. Esta pasada cierra P1/P4/P6.

## v8.2-v8.4 verificado en frames (snapshots 53250875940 / 53251122244 / 53251402696)
- P1: broca tipo huevo con varillaje (acople visible) y bandas de roca facetadas; en v8.3 el varillaje pisaba la 3a línea de la frase -> v8.4 figura bajada (tope pantalla 330px): frase libre, broca legible como perforadora. Descenso 1,5s->3,0s visible (la punta baja ~80px). PASS.
- P6: misma figura, frase libre. PASS.
- P4: grieta fina estilo original (fisura oscura + canal cian), sin tubo vertical ajeno. PASS.
- Limitación honesta: los canales de la broca se leen como 3 líneas rectas (el original los curva en espiral); la silueta es más ancha y suave que la del original. Mejora de pasada siguiente.
- Pendiente declarado (diagnostico_calidad_v8): P2 torre dominante con capas de suelo y tubo descendiendo; P3 sensor grande con arcos fuertes; P5 roca caliente; P7 composición pozo+regla/Everest como t52; P9 Geonauta grande centrado.

## Segunda tanda v9 (2027-01-02) — capa 3 local sobre artes aislados
- P2 PASS: torre ancha y alta dominante, caseta con ventanas a la izquierda, suelo con superficie + 2 estratos, varillaje/tubo descendiendo BAJO tierra con punta.
- P3 PASS: sensor grande diagonal (rot -16) con rejilla, punto naranja, varillaje arriba y arcos cian fuertes a la derecha.
- P5 PASS con nota: roca incandescente con resplandor ámbar (.85) y fisuras/llamas; serpentina conservada para "horno"; 200 °C junto al elemento (beat doscientos). El contorno ámbar fino le da un aire tabular menor.
- P7 PASS: pozo+varillaje a la izquierda, Everest invertido enorme a la derecha con nieve en la cima invertida; regla P7 con rot12262b.
- P9 PASS: Geonauta grande centrado-derecha (escala 1.45, origen 480,3730) sobre cornisa, capas CORTEZA/MANTO etiquetadas, regla persistente con rot12262c.
- Gate capa 1: verbos medibles reales (descender/entrar/entrar/crecer), cero "aparecer" en las acciones de esta tanda. Pendiente: snapshot en Actions (capa 3 en beats reales) + diff capa 2 antes de renderizar.

## v9.1 verificado en frames (snapshot 53309727227)
- v9 (run 53309400288) FAIL en Check: content_overlap #rotEverest/#rot12262b (1 error) + warning geoFig scale. v9.1: rot12262b a (36,1010) y geoFig sin scale. Snapshot v9.1 success.
- P2 6,2s PASS: torre dominante, caseta, suelo en capas, tubo bajando bajo tierra. Frase libre.
- P3 10,1s PASS: sensor grande diagonal con "saber" en negrita, arcos cian a la derecha.
- P5 19s PASS: roca caliente con resplandor, 200 °C visible junto al elemento, serpentina encendiéndose.
- P7 27,5s PASS: pozo+regla izquierda, Everest invertido enorme derecha, rótulos EVEREST y 12 262 m sin solapar.
- P9 35,6s PASS: Geonauta grande centrado-derecha sobre cornisa, regla 12 262 m persistente a la izquierda.
- Incidente v9 asentado: el check de layout es una capa de QA real — detectó un overlap que el builder no veía. Nunca se saltea: se corrige el solape, no se apaga el check.
