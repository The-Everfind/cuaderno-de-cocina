# Entrega única sin duplicados — un entregable, una sola entrega visible

**Versión: v1.0.0 — 2026-12-09 (marca agregada en la auditoría total de sistemas, frente B; sin historial de versiones previo en la skill)**

Impide que el mismo entregable (archivo, adjunto o contenido ya producido) llegue dos veces al mismo chat: antes de enviar se comprueba contra lo ya entregado en el turno y en la superficie paralela (voz y texto cuentan como el mismo turno), y cada archivo se adjunta una sola vez por encargo — p. ej. entregar un PDF tras una llamada de voz con handoff, o reenviar un adjunto después de una compactación. NO usar para versiones nuevas con nombre nuevo (v2, v3…), que son entregas distintas por la regla de nombres de la casa, ni para republicaciones que Sergio pida expresamente.

## La regla (orden de Sergio, 2026-11-29: «Esto es como la tercera vez que tienes ese problema. Así que crea una skill para que eso no vuelva a suceder»)

Un entregable = una entrega visible por chat y encargo. Lo que ya salió por voz, por texto o como adjunto cuenta como entregado: no se repite en la otra superficie ni en el mensaje siguiente.

## Precedente (fundacional, 2026-11-29)

El PDF de ejemplo del documento deslizable (noticia Anthropic/Claude) apareció DOS veces en el chat de LinkedIn, una tarjeta sobre otra; Jarvis lo negó dos veces desde su registro interno antes de ver la captura de Sergio. Tercera ocurrencia del mismo problema, según Sergio.

## Pasos — compuerta previa a todo envío con adjunto o contenido ya producido

1. **Inventario del turno:** antes de adjuntar, listar lo ya entregado en este turno en TODAS las superficies (lo hablado en la llamada y lo escrito en el chat son el mismo turno).
2. **Comprobación mecánica, 3 preguntas:** ¿este archivo ya salió en este chat? ¿cuántas veces va adjunto en este mensaje? ¿es la misma versión o una nueva con nombre nuevo? Si ya salió y no es versión nueva, no se adjunta: se referencia («el mismo PDF de arriba»).
3. **Tras handoff, compactación o continuación:** lo entregado antes del corte se presume ENTREGADO. Reenviar exige verificar primero en el historial del chat que no salió; la duda se resuelve leyendo, nunca reenviando.
4. **Un adjunto por archivo por mensaje:** la línea del adjunto se escribe una sola vez en la respuesta final; prohibido repetirla en un segundo mensaje del mismo turno.
5. **Si Sergio dice que algo llegó duplicado, su pantalla manda:** se acepta, se verifica en el historial y se corrige — jamás se niega desde el registro interno ni se discute lo que él está viendo.

## Límites

- No bloquea entregas distintas: versión nueva con nombre nuevo, otro chat u otro encargo son entregas nuevas.
- No reemplaza a `deliverable_spec_gate` (qué se entrega) ni a la regla de nombre nuevo por versión (`version_en_el_nombre`): esta skill gobierna cuántas veces sale lo mismo.
- Nace por `solucion_permanente_fallas_ia` (falla verificada → skill) y se escribe con `escritura_de_skills`; su distribución al panel corre por `propagacion_actualizaciones_skills`.
