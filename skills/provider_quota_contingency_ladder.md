# Provider Quota Contingency Ladder — Tres planes vivos y escalada en la misma corrida

> Doctrina permanente de la casa (forma completa fijada por Sergio el 2026-11-28: «No voy a seguir pagando. Busca otra forma.» · «Eso quede como un skill permanente» · «Incluso si fallan las contingencias se busca otra forma de publicar» · «No vas a publicar cualquier cosa»). Esta skill manda la ESTRUCTURA y la conducta; el mapeo concreto de proveedores y modelos vive en el documento de flujo vigente (`~/workspace/mecanismo-aplicacion/flujo-herramientas-conectores-v4-2026-11-28.md`, §1 y §5) y esta skill lo referencia — cuando un proveedor cambia, se actualiza el flujo, no la doctrina. Las cifras de cuota viven SOLO en el §5 del flujo vigente; esta skill no las repite.

## Cuándo usarla

- Antes y durante toda corrida cuyo flujo dependa de proveedores externos con cuota o saldo (cazas de noticias, auditoría de foto, árbitro externo, y por extensión cualquier producción que cace, audite o arbitre con APIs).
- En el momento exacto en que un proveedor devuelve error, 429, cuota agotada, timeout o respuesta sin fuentes — ahí se aplica la escalada, no después.

## La doctrina

### 1 · Tres planes vivos, cada uno completo

- El flujo se apoya en **tres planes**: Plan Principal, Contingencia 1 y Contingencia 2. Cada plan cubre **por sí solo** todas las funciones críticas del flujo (en publicación: caza con fuentes citables · auditoría de foto por visión · árbitro externo), con proveedor o modelo **distinto** del plan anterior en cada función, para que la caída de un proveedor nunca deje al sistema sin ruta.
- Un plan solo cuenta si es **EFECTIVO** (precisión de Sergio, 2026-11-28: los planes deben ser «EFECTIVOS… un plan que tiene que funcionar»): verificado en vivo el día de su designación — llamada real de búsqueda con fuentes y llamada real de auditoría de foto (y de árbitro, si la función aplica), ejecutadas y registradas con fecha — y re-verificable después. Un plan que falla su prueba **no se escribe como plan**: se sustituye por otro que funcione antes de cerrar el encargo. Un plan sin evidencia no es un plan: es una suposición, y se declara como tal.
- Antes de la corrida, mapea cada llamada a proveedor que el flujo hará y de qué cuota sale; lee el catálogo vivo o la info de la llave de cada proveedor — la disponibilidad y las cuotas se mueven entre días, y un modelo del catálogo puede estar saturado o sin cuota útil ese día.

### 2 · Escalada automática dentro de la misma corrida

- Al primer fallo de un plan en una función (error, 429, cuota, timeout, respuesta vacía o sin fuentes): **detén las llamadas a ese plan y sigue la MISMA corrida con el siguiente plan** para esa función. Nada de reintentos en ráfaga contra el plan caído: forzar un peldaño agotado arriesga bloqueos más largos y no cambia el resultado.
- El fallo de un plan es un **paso interno** de la corrida, nunca su cierre ni su titular de bloqueo. El reporte declara qué plan cargó cada pieza y qué planes fallaron, con su causa.
- La cadena **NO termina en Contingencia 2** (clausura de Sergio, 2026-11-28: «Incluso si fallan las contingencias se busca otra forma de publicar»): si el Plan Principal, Contingencia 1 y Contingencia 2 fallan en una función, la corrida **sigue buscando otra forma de publicar** — cualquier ruta viva verificada disponible en la casa (otro proveedor conectado, el buscador propio, el panel de prensa como fondo verificado, producción con el mejor material registrado ya verificado) — y publica con esa ruta, declarando la desviación en el reporte. Un corte solo puede cerrar sin publicar por un **bloqueo externo verificado y nombrado con evidencia** (p. ej. la plataforma de destino caída), nunca por agotar la lista de planes.

### 2bis · El saldo pago es el último peldaño — solo cuando lo gratuito se gastó

- **Regla de Sergio (recordada y reafirmada por él el 2026-11-28): el saldo pago se usa SOLO hasta que se gasta lo gratuito** — dicho al revés, que es como se opera: mientras exista una ruta gratuita viva y verificada para una función, el saldo pago de Gemini **no se toca**. El prepago NO es un plan más de la escalera: es la reserva que queda detrás de todos los planes gratuitos.
- **Auditoría previa con lo gratis (orden de Sergio, 2026-11-28):** si una tarea se estima costosa en consumo, se audita y estima primero con **Grok gratis** antes de autorizar gasto del saldo; si la ruta gratuita puede con la tarea, el saldo queda intacto.
- Todo consumo del saldo se declara en el reporte de la corrida (qué función, por qué la ruta gratuita no alcanzó, cuánto se estima gastado). Un consumo sin esa declaración es una falla de la corrida.

### 3 · Prioridad número uno: PUBLICAR

- Ante cualquier conflicto entre una compuerta de proceso y la publicación del corte, **manda publicar** con la mejor ruta viva verificada, y la desviación se declara en el reporte. Ningún corte se pierde por un pretexto de proceso ni por la caída de un solo proveedor. Las compuertas de **calidad** no son «compuertas de proceso»: son parte de la pieza, como mandan los dos puntos siguientes.
- La cadena protege las **funciones de calidad** — búsqueda con fuentes, **ARBITRAJE** y auditoría de foto —, no las elimina (precisión de Sergio, 2026-11-28: «Lo que tú necesitas es el arbitraje… busca otra forma, pero nunca dejar de publicar»): si el árbitro de un plan cae, arbitra el del siguiente plan. Los filtros y las compuertas de una buena publicación se cumplen en **todos** los planes, por la ruta que esté viva.
- «Publicar siempre» **nunca autoriza publicar cualquier cosa** («No vas a publicar cualquier cosa»): sin verificación, sin arbitraje y sin auditoría no hay pieza, haya el plan que haya.
- Toda pieza que pasa en cualquier peldaño sale el mismo día por ese peldaño: una pieza retenida «porque su proveedor original cayó» es una pieza perdida contra un muro de cuota.
- **PUBLICAR INMEDIATAMENTE SI NO SALE A SU HORA** (Sergio, 2026-11-27; verificado a su orden el 2026-11-28 — la regla vivía solo en memoria y NO estaba en esta skill; queda cableada aquí): si por cualquier razón una pieza no se publica a su hora, se publica **inmediatamente en cuanto esté lista y certificada** (Publish Now), sin esperar al siguiente corte ni reprogramarla. Una pieza tarde se publica tarde, jamás se guarda: retener una pieza lista para el slot siguiente es perderla dos veces.

### 4 · Auditoría de foto con doble confirmación

- Ninguna foto se certifica ni se rechaza con un solo modelo de visión sustituto: se exigen **dos modelos de visión de proveedores distintos coincidiendo**. Un veredicto único arrastra la tasa de error que ya produjo falsos positivos en casa (2026-11-28: un modelo :free declaró «NO APTO, artefactos de IA» sobre una foto real verificada, mientras otros dos modelos la aprobaron correctamente).
- Si los dos veredictos discrepan, o un rechazo descansa en un detalle que los píxeles pueden dirimir, **Jarvis inspecciona la foto a resolución nativa** y libera o retiene la pieza bajo su propia responsabilidad editorial, declarando la discrepancia en el kit.
- Los criterios de auditoría son idénticos en todos los planes (escena, texto y marcas, sello, artefactos, veredicto): cambia el auditor, nunca el listón. Antes de confiar en un modelo sustituto, pruébalo con una imagen real y confirma del catálogo vivo que acepta imagen y cuesta $0 bajo la regla de la casa.

### 5 · Cierre del día sobre el peldaño que pasó

- Reporta qué plan cargó cada pieza terminada y qué planes están caídos o agotados, con sus renovaciones, para que la siguiente corrida arranque del estado real y no redescubra el muro.
- Todo peldaño nuevo probado en vivo se escribe **el mismo día** en el cuerpo de la corrida o en el flujo vigente, con su fecha de prueba: la escalera vive en los documentos, no en una conversación.

## Extensión a los roles del board — descenso AUTOMÁTICO (orden de Sergio, 2026-11-30: «ese mecanismo tiene que ser automático, no que yo te lo diga» · «eso queda como parte del skill»)

- La escalera de esta skill rige también para TODO rol del board (productor, juez, árbitro final, firmante) en cualquier frente, no solo para proveedores de publicación. El mapeo rol × tarea con titular + contingencia 1 + contingencia 2 vive en `~/workspace/board-arquitectura/files/plan-contingencia-board-v1.md` y `flujo-roles-board-v1.md`; esta skill manda la conducta, no repite la tabla.
- **El descenso es automático y no espera orden de Sergio ni de nadie**: al primer disparador verificado (cuota agotada, 429, límite de mensajes, caída, verificación, no respuesta en ventana), el rol pasa al siguiente nivel en la misma corrida y el trabajo sigue. Pedir permiso para descender es una falla de aplicación de esta skill.
- Cada descenso se registra en el expediente de la corrida (rol, nivel caído, causa, relevo, hora) y el panel de tareas se actualiza en el mismo acto; a Sergio le llega el REPORTE del descenso ya hecho, no una consulta.
- Solo el fallo de los tres niveles de un rol escala a Sergio, con el estado exacto. Precedente fundacional (2026-11-30): Claude cayó por su límite (hasta 15:20 PT) y Grok por el suyo, y Sergio tuvo que ordenar el descenso a mano dos veces — esa orden manual es la última: desde este asiento, el descenso corre solo.

### Principio general — ninguna IA es irremplazable (orden de Sergio, 2026-11-30 18:07 PT)

- **Ninguna IA del board es irremplazable** — ni Claude, ni Gemini, ni Grok, ni ChatGPT, ni Perplexity, ni ninguna otra, en ningún rol (productor, juez, árbitro, firmante, auditor).
- Si una falla (cuota, límite, 429, caída, verificación, silencio en ventana), se la **reemplaza al cien por ciento de manera inmediata** por el siguiente nivel de su escalera: el reemplazo asume el rol completo y su producto — firma, veredicto, pieza, auditoría — es **definitivo**, no provisional ni «a la espera» del titular.
- El retorno del titular no reabre ni condiciona lo cerrado por su reemplazo; su aporte tardío se registra como anexo.
- Esperar a una IA caída, estacionar un frente «hasta que vuelva» o tratar un reemplazo como parcial es una mala aplicación de esta skill. Solo el fallo de los tres niveles de un rol escala a Sergio.

### Regla Claude — reemplazo al 100 %, jamás esperar (orden de Sergio, 2026-11-30 18:05 PT)

- **Nunca se espera a Claude, en ningún caso.** Su cuota gratuita se acaba muy rápido y se va a acabar todo el tiempo: Claude NUNCA es un punto de espera de ningún frente, firma, arbitraje ni entrega.
- Al primer disparador (límite, cuota, no respuesta), la contingencia de su rol actúa **inmediatamente** y el suplente **lo reemplaza al cien por ciento**: su firma, veredicto o decisión es **definitiva y cierra el asunto con plena validez** — no es provisional ni queda «pendiente de la firma de Claude».
- Que Claude vuelva después no reabre, no bloquea ni condiciona nada: su aporte tardío, si llega, se registra como anexo y no cambia el cierre.
- Ninguna tarea puede quedar estacionada con un faltante del tipo «firma de Claude cuando vuelva» o «retoma a la hora X»: ese faltante es una mala aplicación de esta skill. El frente se cierra con el suplente y el tablero se actualiza en el mismo acto.
- Precedente (2026-11-30): la tarea «Claude — partes 5 a 18 y firma de la convergencia JCES» quedó en 35 % esperando la firma definitiva de Claude horas después de vencido su límite; Sergio lo detectó en el tablero y fijó esta regla. La firma suplente de ChatGPT (FIRMO CON OBSERVACIONES) quedó como cierre definitivo del JCES.

### Paso final de la escalera — reemplazar o excluir, en ese orden (orden de Sergio, 2026-12-01)

- **Orden fijo: (1) REEMPLAZAR** al 100 % por el siguiente nivel (rige el principio general) **; (2) si no es reemplazable** — sin alternativa verificada para ese rol, o el rol exige a esa IA en concreto — **EXCLUIRLA de la operación**: sale del quórum, de los votos esperados y de toda ruta crítica, y la corrida cierra sin ella.
- **Nunca se espera eternamente a una IA que no responde**: ningún asiento queda «en búsqueda» indefinida ni ninguna tarea estacionada «a la espera de» una caída; la decisión se registra en el expediente (IA, rol, paso, causa, hora).
- La exclusión es de la OPERACIÓN, no baja del asiento (convive con «ninguna IA se elimina», 2026-12-01): la IA vuelve cuando responda; mientras tanto no bloquea.
- Precedente: el asiento de Copilot quedó detenido porque su veredicto dependía de su propia respuesta, que nunca llegó; Sergio ordenó cerrar esa lógica.

## Qué NO hacer

- No guardar una pieza lista para el siguiente corte ni reprogramarla: rige §3 (sale inmediatamente en cuanto está lista y certificada).
- No cerrar una corrida ni un corte por el fallo del primer proveedor — eso fue el día perdido del 2026-11-28 (Gemini 402: cero piezas nuevas con tres rutas $0 sin cablear).
- No dar la cadena por agotada en Contingencia 2: rige §2.
- No invocar «publicar siempre» para saltarse la verificación, el arbitraje o la auditoría: eso es publicar cualquier cosa, y está prohibido.
- No escribir como plan una ruta que falló su prueba en vivo ni una sin evidencia en vivo de hoy: se sustituye por una que funcione antes de cerrar el encargo.
- No pagar, recargar ni activar saldo de ningún proveedor para «desbloquear» una corrida sin orden expresa de Sergio: la ruta se declara caída y se escala al siguiente plan.
- No reintentar en ráfaga contra un 429 o una cuota agotada.
- No presentar como «plan» una ruta sin evidencia en vivo de hoy.
- No bajar el listón de certificación porque el auditor sea sustituto: doble confirmación e inspección propia son la forma de mantenerlo, no de relajarlo.
- No estacionar una tarea, ronda o cierre «a la espera de» una IA caída ni dejar un asiento «en búsqueda» indefinida: rige el paso final de la escalera — reemplazar y, si no es reemplazable, excluir.

## Available connectors

- [Tavily](~/workspace/custom-connectors/custom.tavily/CONNECTOR.md) — caza principal: búsqueda con fuentes citables.
- [Firecrawl](~/workspace/custom-connectors/custom.firecrawl/CONNECTOR.md) — extracción de fuentes primarias y búsqueda de tercera línea.
- [Cloudflare Workers AI](~/workspace/custom-connectors/custom.cloudflare-workers-ai/CONNECTOR.md) — visión (auditoría de foto) y texto en su propio pool diario de neuronas.
- [OpenRouter](~/workspace/custom-connectors/custom.openrouter/CONNECTOR.md) — modelos :free únicamente (regla de la casa): visión y árbitro de contingencia.
- [Groq](~/workspace/custom-connectors/custom.groq/CONNECTOR.md) — árbitro de texto rápido del plan principal.

## Alternatives for better results

- Corre el mapa de cuotas como pre-vuelo antes de un lote grande: descubrir el muro a mitad de lote cuesta las piezas que ya estaban listas.
- Cuando la cuota es finita, ordena la cola para que las piezas prioritarias auditen y publiquen antes que las de parrilla: el pool del día se gasta en orden de cola.
- Cuando dos rutas pueden pasar las mismas compuertas, prefiere el proveedor con pool diario propio antes que esperar una renovación; guarda la ruta en espera para el trabajo que solo ella puede hacer.
