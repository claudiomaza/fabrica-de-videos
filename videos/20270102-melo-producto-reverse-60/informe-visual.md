# Informe visual — Melo (reverse DhsirQlBfpB)

## v1 copia identica (2027-01-02)
Original medido: 13,4 s, fondo negro con resplandores azules, titular cinetico con caja en la palabra clave, logo/chips, tarjeta clara con mockups, tarjeta lyrics, ads, NFC y comment. Audio original: musica sin voz hablada; nuestra version lleva UNA voz Edge (JorgeNeural, decision de pronunciacion 2027-01-02) con el guion en pantalla.
- P1 PASS: titular 2 lineas con caja en "free", logo MELO menta + punteado, chips FREE/OPEN SOURCE + ANDROID/KOTLIN en beats.
- P2 PASS: chips por fuente en beats, tarjeta clara "Your music. Your space." con 3 mockups genericos dentro de la tarjeta.
- P3 PASS: tarjeta lyrics con lineas que se encienden y barra de progreso seekable; chip LIQUID GLASS UI.
- P4 PASS: tarjeta roja ADS con X y chip ZERO ADS FOREVER.
- P5 PASS: dos telefonos You/Friend con ondas NFC y chip NFC LISTENING ROOM.
- P6 PASS: tarjeta COMMENT con marco que se dibuja, texto MELO tipeado, boton y flecha.
- Pendiente: snapshot en Actions (capa 3 en beats reales) + diff capa 2 antes de renderizar. Gate capa 1: verbos medibles declarados en storyboard.json.

## v1 verificado en frames (snapshot 53314124460)
- P1 PASS (0,8s/2s): titular con caja en "free", logo MELO, chips FREE/OPEN y ANDROID/KOTLIN en beats.
- P2 DEFECTO MENOR (7s): a los 7s solo el chip YT Music quedo visible (Spotify 7,14 entra despues); tarjeta clara aun no entro (entra con "one" 9,54) — el original ya muestra tarjeta+3 telefonos a los ~6s. Mejora: adelantar tarjeta a "Spotify" (7,14).
- P3 PASS con nota (12,5s): tarjeta lyrics + barra avanzando; las lineas se ven grises (lin1/lin2 ya encendidas y apagadas por beat "dynamic" 13,98; a las 12,5 lin1 deberia estar blanca... revisar v1.1: offset de fill).
- P4 PASS con nota (16,9s): tarjeta ADS con X; titular/chip atenuados (transicion de entrada) — v1.1: entrada desde 0.35 en vez de 0.
- P5 PASS con nota (20s): telefonos You/Friend; ondas aun no (entran con "listening" 20,56) — igual que el original a ese beat.
- P6 PASS (24s): tarjeta COMMENT dibujandose, MELO tipeado con cursor, boton azul.
- Pendiente v1.1: adelantar tarjeta P2 a "Spotify"; revisar fill de lin1; entradas de titular desde 0.35 (P4/P5).

## v2 geometria medida contra el original (2027-01-02)
Original medido por bandas/bbox (escala x2 a 720): titular y186-254 (1 linea salvo P1), caja P2 x240-438; tarjeta clara x82-636 y~462-922 (tiles de fuente arriba), logo y608-664, chips y718-834; lyricsCard x120-600 y582-808; adsCard x216-502 y556-814 chip y830; NFC phones x244-478 y624-828 chip y~816; comment x76-642 y596-830.
Correcciones v2: tiles con icono+label (no chips de una linea), titular 1 linea con clave serif y caja medida en runtime (getBBox del tspan -> path, seekable), tarjetas/monitores en esas coords, titulares P3 secuenciales por beat (liquid glass / word-synced / dynamic album colors). Pendiente: snapshot Actions con cajas reales.
