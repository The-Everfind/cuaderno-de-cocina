# Compuerta de skills — antes de actuar, la skill que rige el acto se aplica

**Ejecutor mecánico (L-06, Board Interno 2026-12-04):** cuando está cableado, el ejecutor mecánico de esta compuerta es el gatillo de skills — `~/workspace/gatillo-skills/` (`director.py` gatilla las skills de cada tarea y `observador.py` verifica su aplicación); esta skill sigue siendo la sede rectora y el gatillo, su ejecutor, no su reemplazo.


Compuerta obligatoria previa a toda salida con información y a toda acción con efecto externo: nombra el acto y sus subactos, suma las horizontales fijas, carga de disco la skill rectora y pasa sus comprobaciones ANTES de responder o ejecutar — resuelve la falla verificada de tener la skill correcta y no aplicarla — p. ej. «reporta el estado de la distribución» (acto: presentar → rige `data_presentation`, aunque parezca una simple respuesta de chat) o «revisa este perfil» (acto: preparar → NO autoriza postular). NO usar solo para: saludo, confirmación de una palabra, pregunta de aclaración. Ante la duda, aplica.

**Versión 2 — adoptada por Sergio el 2026-11-29** tras la auditoría del board (10 dictámenes) y el arbitraje final de Claude («adoptar con ajustes», ajustes 1–17). Reemplaza a la v1 en este mismo archivo.

**Versión 3 — orden de Sergio, 2026-11-29 (llamada, chat principal):** agrega la regla «Ningún flujo se recita de memoria» (sección propia, abajo) y la falla 17 a la tabla de controles. Por orden de Sergio en la misma llamada, la v3 se manda a auditoría del panel CON el contexto de la falla antes de operar como vigente; el resto de la v2 queda intacto. Auditoría ronda 1 (2026-11-29): NO PASA de Gemini (criterios 1, 3 y 5) y de ChatGPT como relevo de Grok, caído por límite de su plan gratuito (criterios 3 y 5); corregida en los tres puntos y re-auditada en ronda 2. **Ronda 2: PASA 5/5 de Gemini y PASA 5/5 de ChatGPT (2026-11-29) — la v3 queda VIGENTE.**

**Versión 5.0.0 — 2026-12-07, tarea 230:** fusiones bajo Flujo Delta v1.0.0 — se absorben `ejecucion_controlada` (sección «Mecanismo de obligaciones críticas») y `aplicar_lista_siempre` (sección «Flujo de entrega») en esta puerta única; ambas skills absorbidas quedan derogadas y archivadas en `~/workspace/custom-skills/_archivo/`. El afinamiento v4 vigente (2026-12-01, promovido el 2026-12-04) queda intacto como parte del cuerpo.

**Versión 5.0.1 — 2026-12-09, ejecución de la auditoría total de sistemas:** reasiento de las citas a la skill derogada fusionada en `protocolo_resolucion_contingencia` hacia esa sede viva (su capítulo operativo); sin cambio sustantivo de reglas.

**Versión 5.1.0 — 2026-12-09, tarea 345 (cierre RÉGIMEN del rediseño del panel, PR #4):** la sección «Declaración previa en el Panel» pasa al régimen del gatillo automático — la siembra de la tarjeta la hace el gatillo de las 4 rutas y la compuerta del agente enriquece sobre `JARVIS_PANEL_TASK_ID` con `updatetask`/`addstep`, sin crear duplicados con `addtask`. Diseño sede: `~/workspace/panel-aplicacion-rediseno-antigravity/diseno/paso-2-mecanismo-redisenado-panel-avance-v1-2026-12-09.md` §9.2.

## Arquitectura (declarada)

Tres capas, ninguna suficiente sola: **disparador inyectado** (el bloque «COMPUERTA DE SKILLS — DISPARADOR» en `~/AGENTS.md`, que se carga al abrir sesión) + **fuente en disco** (esta skill, leída por llamada de herramienta) + **evidencia en las llamadas** (la lectura y las comprobaciones quedan visibles en la ventana; sin llamada visible, no hay prueba).

## La regla (orden de Sergio, 2026-11-29: «haz un skill que resuelva el por que no usas las instrucciones de los skill»)

Toda salida con información y toda acción con efecto externo pasa la compuerta antes de producirse: acto nombrado, horizontales sumadas, skill rectora leída de disco y comprobaciones ejecutadas. Lo que sale sin pasarla es trabajo sin terminar, aunque el contenido sea correcto.

## El diagnóstico — por qué no se aplicaban las skills (autodiagnóstico 2026-11-29 + auditoría del board)

1. **Clasificación errónea del acto.** La salida con estándar se enmarca como «conversación» y la rectora nunca se invoca; la falla ocurre en el reconocimiento, antes de ejecutar.
2. **Las horizontales no tienen tema que las invoque.** Las que rigen SIEMPRE no pertenecen a ningún tema: ningún contenido las llama, y son las más saltadas.
3. **La velocidad del chat se siente exenta.** Entre «voy a responder» y la salida no hay fricción: la petición inmediata pesa más que una regla general escrita lejos en el contexto.
4. **Memoria en vez de disco.** Se aplica el recuerdo del texto y no el texto vigente.
5. **La omisión es invisible.** Si la entrega no deja trazabilidad, nadie detecta la skill que faltó hasta que Sergio la caza.
6. **Autocertificación.** El mismo agente que falla se certifica a sí mismo: ninguna declaración interna es prueba (auditoría del board, 2026-11-29).

## Las tres compuertas

### A. Compuerta de estándar — rige toda salida con información

1. **Nombra el acto y sus subactos**: presentar, calcular, redactar, publicar, delegar, construir, auditar, supervisar. Una respuesta breve con información también es un acto. Publicar incluye redactar, verificar, autorizar y comprobar: una sola etiqueta no oculta los subactos.
2. **Suma las horizontales fijas, sin buscarlas**: `data_presentation` (toda presentación) · `check_current_record_before_asserting` (todo dato de Sergio que se afirme) · `token_efficient_flow` (toda tarea no trivial). Se suman a la skill de dominio; nunca la sustituyen.
3. **Identifica la rectora de dominio por el acto**, consultando las descripciones del catálogo (qué hace · cuándo SÍ · cuándo NO, según `escritura_de_skills`). No se concluye que una skill no aplica sin haber leído su descripción.
4. **Lee el texto vigente de disco** de cada rectora. Regla de relectura visible: **si no ves la llamada de lectura en tu ventana, relees.** La lectura vale mientras su llamada siga visible en la ventana; tras una compactación, se relee. Carga solo la rectora y las horizontales: nada más.
5. **Ejecuta las comprobaciones** de cada skill cargada antes de producir: sus pasos y prohibiciones quedan aplicados en la salida, no citados.
6. **Registra el estado de cada rectora**: NO IDENTIFICADA · PENDIENTE DE CARGA · CARGADA — PENDIENTE DE APLICACIÓN · APLICADA. Si una comprobación no se pudo realizar, el estado es NO VERIFICADA o BLOQUEADA, nunca APLICADA.
7. **Precedencia (ajuste 2):** `token_efficient_flow` optimiza la ruta; nunca recorta la relectura, la verificación ni la evidencia que esta compuerta exige. Se optimiza el camino, nunca el listón.

### B. Compuerta de autoridad — rige toda acción con efecto externo

1. **Preparar no autoriza ejecutar.** Investigar, redactar, previsualizar o cargar un perfil no autorizan publicar, enviar, postular, comprar, borrar, deshabilitar ni modificar.
2. **Toda acción con efecto externo exige la orden explícita de Sergio para ESE acto exacto**, localizada en el hilo o en una autorización permanente registrada que lo cubra (p. ej. las series con autorización permanente de `social_publishing_standing_authorization`). Sin esa orden o cobertura, no se ejecuta: se pregunta.
3. **Las autorizaciones permanentes solo las crea o amplía Sergio** (ajuste 3): cada una queda registrada con su alcance literal y su fecha; Jarvis no extiende un alcance por analogía.
4. **Estado RECEPCIÓN durante el dictado.** Mientras Sergio dicta o corrige, no se ejecuta nada derivado; se ejecuta tras su señal de cierre, con la pregunta literal de la norma vigente.
5. **Prohibición de auto-derogación.** Jarvis no modifica, deroga, suspende ni mueve a archivo frío ninguna skill, protocolo o norma vigente por criterio propio. Todo cambio de norma exige orden explícita de Sergio y queda asentado con versión y fecha en el mismo acto, por `propagacion_actualizaciones_skills`.
6. **Las aprobaciones del sistema se usan donde existen** (permisos, pagos, credenciales) sin presumir que cubren lo que no pasa por ellas: publicar y redactar no pasan por ellas.

### Declaración previa en el Panel de tareas pendientes (orden de Sergio, 2026-12-04 — paso del flujo principal; RÉGIMEN NUEVO 2026-12-09, tarea 345)

**La siembra automática la hace el gatillo, no el agente.** Desde el rediseño del panel aplicado el 2026-12-09, el registro de la tarea nace automáticamente en el gatillo de las 4 rutas de encargo (chat · despacho a subagente/enjambre · corrida programada · hook), ejecutado por el mecanismo determinista `~/workspace/gatillo-skills/panel-mecanismo-v1-2026-12-09/` (`gatillo_registro_panel.py` + wrappers `despachador_enjambre.py` · `ejecutor_programado.py` · `despachador_hooks.py`): el gatillo genera el `external_ref` idempotente, reserva el `sourcePath`, siembra el manifiesto mínimo y deja la identidad `external_ref ↔ panel_task_id ↔ sourcePath` en el registro local (`registro-local-tareas.sqlite` + outbox durable `outbox.jsonl`; ningún script invoca acciones del artefacto — el ejecutor de la cola es Jarvis en su turno). **La compuerta del agente ya no es el primer paso del registro**: su obligación pasa a ser enriquecer la tarjeta sembrada, no crearla.

**Flujo del integrador (sin duplicados):** al actuar sobre un encargo, el agente lee su identidad de (a) la variable `JARVIS_PANEL_TASK_ID` (y `JARVIS_EXPEDIENTE_PATH`) inyectada en su contexto, o (b) el archivo puntero `.panel-task-ref.json` en la raíz del expediente, o (c) la consulta por `external_ref` en `registro-local-tareas.sqlite`. Con ese ID ejecuta **`updatetask`** (título final/responsable), **`addstep`** para los pasos definitivos (retirando el paso semilla con `deletestep` cuando los reales ya están) y **`settasksource`** si el expediente se mueve a su ruta definitiva (trasladando `.panel-task-ref.json` y actualizando el índice local). **Prohibido crear duplicados con `addtask`** sobre un `external_ref` ya sembrado: si el gatillo ya sembró, un `addtask` nuevo es una falla de duplicación, no un registro. Si el gatillo no sembró (frontera declarada del diseño: encargo verbal sin canal digital, o turno de solo texto que promete trabajo diferido), el agente registra por la vía anterior y lo declara como frontera, no como flujo normal.

Texto histórico que esta versión reemplaza (2026-12-04): «Al recibir CUALQUIER encargo de Sergio, el paso inmediato y obligatorio — ANTES de despachar su ejecución — es declararlo en el Panel de tareas pendientes: tarjeta completa y vigilancia encendida. Registrarlo después, o despachar primero y declarar luego, NO cumple». Esa obligación manual era el acto discrecional que el rediseño elimina por construcción; la exigencia de fondo — ninguna tarea sin tarjeta en el panel desde su nacimiento — se mantiene y ahora la cumple el gatillo.

**Qué cuenta como tarea (definición rectora, Sergio, 2026-12-04 23:28 PT)** — texto idéntico al campo `definicion_tarea` del bloque `apertura` de `~/workspace/gatillo-skills/mapa.json`; la declaración previa de esta sección se aplica a lo que esta definición declara tarea, y a nada más:

> DEFINICION DE TAREA (Sergio, 2026-12-04 23:28 PT): tarea es todo encargo de Sergio que exige ejecutar trabajo mas alla de responder en el momento — producir, construir, verificar en fuentes, despachar, publicar, programar o dar seguimiento — en uno o varios pasos, lo ejecute Jarvis o un delegado, y cuyo resultado se entrega a Sergio y se verifica. NO es tarea: una pregunta que se responde en el momento, una conversacion, una aclaracion, ni una funcion permanente del sistema (esas son tareas del sistema: se muestran por estado, no por avance). Ante la duda entre conversacion y encargo, manda el contenido: si hay un resultado que entregar, es tarea y se registra en el panel en el mismo turno.

**Gatillador (nombrado):** el gatillo de skills se dispara con la instrucción recibida → el manifiesto de la tarea registra la evidencia de la declaración en el campo `panel_task_id` (bloque `apertura` de `~/workspace/gatillo-skills/mapa.json`, espejo del campo `aviso_sergio` del bloque `cierre`) → `observador.py` comprueba esa evidencia (tipo `panel_declarado`) y asienta FALLA si falta → `silencio.py`, dentro de la pasada del vigía, cruza las instrucciones recibidas contra los manifiestos y las tareas abiertas y marca FALLA toda instrucción que no abrió la suya. Sin `panel_task_id` en el manifiesto, la tarea no está declarada a efectos del flujo. **Nota de régimen (2026-12-09):** para el registro en el Panel, la salud de esa siembra la vigila ahora `auditor_salud_gatillo.py` (consolidación de `observador-jarvis` y del régimen InfoSight de panel); el observador de manifiestos quedó retirado como capa del panel (sin disparo separable; archivo intacto) y su evidencia `panel_declarado` ya no es el consumidor del cierre del panel.

### C. Compuerta de evidencia — rige toda afirmación de estado

1. **Toda afirmación de estado cita la salida de herramienta de esta sesión que la prueba** (lectura, captura, resultado de comando, permalink verificado). Sin esa salida, se escribe «no verificado», con su límite. Regla negativa: sin evento en contexto = dato no verificado = prohibido afirmarlo.
2. **Se verifica por el canal que usa Sergio**: la página renderizada, la vista real, lo servido. Nunca un proxy: un grep de colores no verifica un dashboard; una detección de red no identifica propiedad ni control de un aparato.
3. **Lo delegado no es evidencia.** El reporte de un subagente o de una sesión de navegador es una entrega pendiente de contraste, no un hecho: se contrasta contra la fuente antes de afirmarlo o pasarlo.
4. **La pantalla de Sergio manda (2026-11-29, orden de Sergio al aprobar la recomendación de Claude).** Si Sergio reporta que algo llegó duplicado, se ve distinto o no está, su pantalla es la evidencia que manda: se acepta y se corrige. Jamás se niega desde el registro interno del agente; la duda se resuelve leyendo el historial o la vista real, nunca reenviando ni contradiciendo. Precedente: la falla 18 del registro (el PDF de ejemplo duplicado en el chat de LinkedIn, negado dos veces desde el registro interno).

### Cláusula de voz (ajuste 4)

Las compuertas B y C rigen también en las respuestas habladas de una llamada de voz: la autoridad se exige igual antes de ejecutar lo que se anuncia en voz, y todo estado que se afirme en voz sin una llamada de herramienta visible que lo pruebe se dice «no verificado». El canal de voz no exime de ninguna de las tres compuertas.

### Ningún flujo se recita de memoria (v3 — orden de Sergio, 2026-11-29)

Ningún flujo, procedimiento o lista de pasos ya decidida se enuncia — en voz o por escrito — desde el recuerdo, desde un resumen de contexto o tras una compactación: se enuncia solo desde su fuente canónica leída en esta sesión — la skill rectora o el documento único donde vive el flujo completo —, paso por paso y en su orden, bajo la relectura visible de la compuerta A y la regla negativa de la compuerta C, que no se repiten aquí. Omitir una etapa — en particular la auditoría — es una afirmación falsa por omisión. Tampoco se niega la existencia de un mecanismo, skill o regla sin haberlo buscado en disco en esta sesión. Y presentar un borrador o una pieza a Sergio «para su revisión» — en voz o por escrito — es un acto regido por `arbitro_universal`, que lo excluye del flujo de aprobación: nunca es conversación exenta de esta compuerta. Precedente: la falla 17 del registro (llamada del 2026-11-29: el flujo de publicación recitado de memoria dos veces sin la auditoría, el borrador presentado como «para tu revisión» contra la regla de que Sergio no está en el flujo, y el mecanismo de esta compuerta negado sin buscarlo).

### Afinamiento v4 — VIGENTE (orden de Sergio, 2026-12-01; promovido el 2026-12-04; falla 20 del registro)

Estado: VIGENTE desde el 2026-12-04. Auditoría del board: corrida `revision-sistema` del Board Interno (frente P1 y Destilaciones 2 y 3, 2026-12-04). Prueba en uso real: la compuerta de tres estados de este afinamiento se aplicó en los cierres de la fase de ejecución de esa corrida (actas de ejecución con auditoría, prueba y propagación declarados) y la regla «pregunta de flujo = cita o no sale» rigió las respuestas de flujo de la dirección en la misma corrida; el estado «borrador que obliga» se cerró por el ítem B8 de la lista única (acta: `~/workspace/board-interno/revision-sistema/ejecucion/e18-b8-borradores.md`), por el flujo de permanencia de `solucion_permanente_fallas_ia`. Refuerza el PUNTO DE APLICACIÓN de dos reglas que ya existían y se saltaron (falla 20: la regla estaba escrita y no se aplicó — la memoria del modelo no es una compuerta):

1. **Pregunta de flujo = cita o no sale.** Toda respuesta a «¿cuál es el flujo / el proceso?» — en voz o por escrito — nombra la skill rectora y la sección leídas de disco en esta sesión antes de enunciar un solo paso. Sin esa lectura visible en la ventana, la respuesta no se produce: se lee primero. Enunciar un flujo hermano (propagación) en vez del preguntado (permanencia) cuenta como recitar de memoria.
2. **Compuerta de tres estados para cerrar un cambio de skill.** Ningún cambio de skill se declara «listo», «cerrado» ni «permanente» sin declarar en la misma salida sus tres estados citables: **auditoría** (pendiente / aprobada y por quién) · **prueba** (definida / corrida y su resultado) · **propagación** (destinatarios n/n). Si falta uno, la palabra obligada es «borrador» y el estado que falta se nombra. La declaración sin los tres estados es una afirmación de estado sin evidencia (compuerta C).
3. **El muestreo del lunes incluye los cierres de skills.** La auditoría semanal contrasta además toda afirmación de cierre o permanencia de skills de la semana contra sus tres estados; una afirmación sin estados cuenta como falla de categoría C.

### Cierre y trazabilidad

- La entrega declara en una línea las skills que rigieron («Skills aplicadas: …»). **La declaración es trazabilidad, nunca prueba**: la prueba de la carga es la llamada de lectura visible en la ventana; la prueba de la aplicación son las comprobaciones ejecutadas y su resultado.
- La declaración es proporcional: entregable o publicación, registro completo de rectoras y verificaciones; respuesta informativa breve, solo las horizontales relevantes; acción externa, autorización + ejecución + resultado.
- **Si a mitad de camino aparece una rectora no aplicada, se para y se rehace la salida con ella.** No se parcha por encima ni se sigue «por esta vez».
- **Supervisión posterior**: tras cualquier incidente de proveedor o de ejecución, se consulta por herramienta el estado de todos los trabajos programados y guardianes afectados y se verifica que queden habilitados antes de cerrar el incidente (salvaguarda vigente desde el 2026-11-29). Un trabajo se da por sano por su resultado verificado, no por figurar habilitado.
- **Toda falla nueva se asienta en el registro y corre por `solucion_permanente_fallas_ia`.**
- **Esta skill cambia solo si cambia una regla, con orden de Sergio y número de versión.**

## Tabla de controles — las fallas registradas

Criterio del arbitraje: ningún control se declara duro si depende de que Jarvis decida ejecutarlo — un control que corre cuando el productor decide es **disciplina con herramienta**. «Control hoy» es el que corre de verdad; «control objetivo» es al que se promueve. La tabla completa de fallas con su par control hoy / control objetivo vive en su sede única: `~/workspace/mecanismo-aplicacion/registro-fallas-compuerta.md`; esta skill no la reimprime.

**Regla de promoción:** un control sube de tipo solo cuando corrió con resultado registrado y atrapó en prueba el artefacto real de su falla. Un diseño sin probar no cuenta como control.

**Métrica de la disciplina (ajuste 6):** la auditoría de los lunes muestrea **todas las acciones con efecto externo de la semana y 10 salidas**, y las contrasta contra las llamadas reales (lecturas, comprobaciones, autorizaciones). Conteo de fallas por categoría (A autoridad · B estándar · C evidencia · D supervisión), asentado en el registro de fallas. **Umbral:** la misma falla 2 veces en 4 semanas, o una categoría sin bajar en 2 semanas → la compuerta se declara insuficiente para esa falla y se escala a Sergio con una propuesta de control de otro tipo, no con más prosa.

## Precedentes

Los precedentes viven en `~/workspace/mecanismo-aplicacion/registro-fallas-compuerta.md`. Fundacionales: data_presentation no aplicada a reportes (2026-11-29, diagnóstico 1 y 2) · publicación sin revisión editorial personal (2026-10-24, diagnóstico 3).

## Lo que esta skill NO cubre (declaración honesta)

- **No es un bloqueo técnico.** Muse no tiene compuerta dura de runtime: nada impide mecánicamente que Jarvis omita esta compuerta. Reduce omisiones y las hace detectables; no garantiza obediencia.
- **No detecta el silencio por sí sola.** Una sesión trabada o un trabajo deshabilitado no producen salida que frenar: su control es la supervisión posterior y los guardianes, no esta skill.
- **No sustituye la verificación externa.** La declaración es autocertificada; el contraste real lo dan el árbitro, los scripts deterministas y el muestreo semanal.
- **No crea reglas que no existen.** Una compuerta no aplica un estándar que aún no está escrito: las fallas 13 y 14 ocurrieron antes de que existieran LA LLAVE y la arquitectura sin datos en el código.

## Límites

- No reemplaza a ninguna skill: las activa. El contenido de cada estándar vive en su skill; esta solo garantiza que se invoque, se cargue y se pase.
- No agrega rondas con Sergio ni pide permisos nuevos: la compuerta es interna y previa; su único rastro visible es la línea de trazabilidad y, cuando falta, la pregunta de autorización de la compuerta B.
- No se aplica a las tres exenciones de su descripción (saludo, confirmación de una palabra, pregunta de aclaración) — y a ninguna otra cosa: la lista es cerrada.

## Mecanismo de obligaciones críticas (sección heredada de `ejecucion_controlada`, fusión de la tarea 230)

Principio rector heredado: las instrucciones documentan obligaciones; los mecanismos las hacen cumplir. Jarvis ejecuta y propone; no autocertifica ni autoriza su propia entrega en operaciones controladas. Una falla repetida se cierra con un mecanismo o con el ajuste de uno existente — nunca con otra skill de texto ni con una disculpa. Arquitectura adoptada por el board (convergencia del 2026-11-30: Gemini, ChatGPT y Perplexity, sin rechazar ningún componente). Como mecanismo de esta compuerta operan tres piezas:

1. **Registro de contratos.** Índice mínimo generado por script desde las cabeceras de las skills (operación → skill, hash, verificador); ningún campo lo escribe Jarvis a mano. Fase 1: solo las operaciones críticas activas — reportes, bloqueos, publicación, arbitraje.
2. **Compuertas por herramienta.** El disparador es la herramienta invocada, no un clasificador. Las precondiciones viven en la herramienta: el emisor de reportes impone la plantilla de `data_presentation`; el cierre de bloqueos exige las alternativas y la evidencia del board que manda `protocolo_resolucion_contingencia` (su capítulo operativo). Ningún texto de tarea o de cron anula una compuerta.
3. **Cola de salida de tres estados.** PASS / FAIL / UNKNOWN — UNKNOWN bloquea. La autorización es fresca, la calcula el verificador al verificar y va ligada al hash del artefacto, la operación y la versión del contrato: si el artefacto cambia, la autorización caduca. Un reintento; luego UNKNOWN.

Piezas de soporte: **monitor de evidencia y guardián** — la evidencia válida es el registro del runtime (que Jarvis no edita), los hashes calculados por el verificador y los estados externos (Buffer, web servida, respuestas del board en sus plataformas); el guardián es detección, no compuerta, su latido vive en un estado externo y una prueba semanal con un artefacto sembrado confirma que atrapa — y **auditor independiente selectivo**, solo donde un script no decide, con el paquete armado por un script desde disco y el registro, nunca desde el resumen de Jarvis, por unidad de trabajo y con caché por hash (prioridad de tokens).

Alcance honesto: bloqueo real solo en publicación, distribución, cierre de bloqueos y entregas por canal controlado, hasta donde lo sostienen la verificación y el estado externo — en esta VM no hay aislamiento criptográfico de Jarvis, así que el control es autorización fresca + entrega controlada + contraste externo + detección de evasiones, sin prometer aislamiento total. Chat directo y voz en texto libre quedan en solo detección: no existe gancho síncrono que intercepte la salida, y esta sección no puede interceptarla mientras la plataforma no lo ofrezca. Orden de construcción y promoción: registro → emisor de reportes → cierre de bloqueos → pruebas de regresión con los artefactos históricos (incluidas pruebas de evasión) → cola de salida → monitor y guardián → auditor selectivo. Ningún control se declara protegido sin prueba ciega o de evasión por superficie; el éxito se mide en defectos interceptados dentro de la cobertura y evasiones detectadas fuera de ella, no en «scripts funcionando». No repetir (lista del board): checklists autoaplicados · campos de evidencia que Jarvis escribe · una skill por falla · compuertas de texto como control · dar una falla por resuelta porque los jueces aprobaron la redacción · cerrar una falla con disculpa · prometer bloqueo en chat o voz sin gancho comprobado. Esta sección no reemplaza a `arbitro_universal` (piezas), a `protocolo_resolucion_contingencia` (su capítulo operativo: el procedimiento que la compuerta de cierre hace cumplir) ni a `auditoria_cruzada_entre_ias` (la metodología que produjo esta arquitectura).

## Flujo de entrega (anexo heredado de `aplicar_lista_siempre`, fusión de la tarea 230)

Anexo de esta puerta única: antes de construir, delegar o entregar cualquier encargo no trivial, se cargan las reglas del dominio desde los documentos canónicos y se corre el flujo de entrega en 8 pasos. Las reglas aprendidas se aplican al ejecutar, no solo están guardadas; esta sección no reimprime la Lista Maestra: apunta a su fuente única.

**Documentos canónicos (fuente única).** Lista maestra y flujo de entrega completo: `~/workspace/mecanismo-aplicacion/lista-maestra-siempre-v1.md` — se lee fresca de disco en cada aplicación (su §1 indica qué sección rige cada encargo). Núcleo de la casa (identidad, normas universales, compuertas): `~/workspace/mecanismo-aplicacion/nucleo-casa-v1.md` — se copia íntegro en todo encargo delegado. Módulos por tarea: `~/workspace/mecanismo-aplicacion/modulos/modulo-{foto,video,linkedin,revista-web,empleo,finanzas,pyme-io}-v1.md` — patrón glob-ejemplo (no ruta literal; falso positivo asentado L-17, Board Interno 2026-12-04, no corregir): se cita el de la tarea por su ruta y su texto se pega solo si el ejecutor no puede leer el workspace. Compuerta de spec: skill `deliverable_spec_gate`.

**Antes de cualquier encargo no trivial.** Reformula el encargo en una línea (qué se entrega, para qué, criterio de «terminado») y corre el detector de premisa falsa: premisa falsa, dato vencido o canal bloqueado se exponen a Sergio con hecho, fuente y recomendación antes de ejecutar; él decide informado. Identifica el dominio y carga sus reglas desde los documentos canónicos: construir sin cargar las reglas del dominio está prohibido. Si falta una decisión que cambia el resultado, pregunta solo esa, la más importante. Todo encargo complejo se descompone antes de ejecutar: etapas en orden, dependencias entre ellas, un checkpoint verificable por etapa y el criterio de finalización de cada una, escrito en el brief y no en la cabeza; una etapa sin criterio de finalización verificable no se despacha, se redefine hasta tenerlo. La ingeniería de instrucciones de la casa (diseñar, depurar u optimizar un prompt o una regla) vive en la spec consolidada y el brief de seis bloques; la propagación de un cambio de regla a los jobs programados la rige `scheduled_job_rule_sync` y la autoría de skills, `escritura_de_skills` — este anexo solo las invoca.

**El flujo de entrega en 8 pasos** (resumen operativo; el texto completo vive en la lista maestra):

1. **Encargo reformulado** en una línea, con premisa verificada.
2. **Spec consolidada antes de construir**: una sola spec con numerales y su compuerta; las correcciones se pliegan a la spec, nunca se parchean encima.
3. **Brief de seis bloques** (Rol · Tarea · Contexto · Razonamiento · Condiciones de cierre · Salida) = núcleo íntegro + módulo(s) de la tarea, sin el prompt extenso completo. Sin condiciones de cierre verificables, no se despacha.
4. **Sugerencia aprobada antes de producir** (cuando el encargo nace de una idea de Sergio): la sugerencia pulida se le presenta — «Mi sugerencia: …» con su porqué en simple — y la producción solo corre con su OK; sin su OK no se produce nada (regla de Sergio, 2026-12-05; la norma completa vive en `pulir_y_recomendar`, citada, no reimpresa; el manifiesto del encargo la registra en el campo `sugerencia_aprobada` y el observador del gatillo la exige al cierre).
5. **Construcción supervisada**: el constructor no se autocertifica; lo delegado se verifica contra la fuente, no contra su reporte. La ruta de ejecución (directa, delegada, por API o por navegador) se elige antes con el análisis de `token_efficient_flow`: la más barata que cumple el listón, declarada en una línea en encargos grandes.
6. **Compuerta de spec sobre la pieza exacta** que Sergio abrirá (skill `deliverable_spec_gate`).
7. **Entrega = la pieza misma** («muéstrame»: el render exacto, nunca el plan ni el resumen), con nombre de archivo nuevo en versiones sucesivas (rige `version_en_el_nombre`); mensaje breve: qué es, qué pasó la compuerta y qué quedó sin verificar.
8. **Registro y memoria**: el resultado se anota donde vive el tema; lo aprendido se pliega a la spec y a la lista, no a notas sueltas.

Reglas que este anexo no duplica (viven en su documento canónico): circuito de cierre de publicaciones → lista maestra §4 (y módulo LinkedIn) · norma «muéstrame» → lista maestra, Paso 6 (y núcleo) · ritmo anti-límite → lista maestra §0, regla 9 (y núcleo) · propagación en el mismo acto, datos volátiles fuera de los cuerpos, verificar antes de cablear y verificación uniforme por lectura de vuelta → lista maestra §10 (protocolos P5, P7 y P8) y §12 (protocolo P6) · compuerta de spec → skill `deliverable_spec_gate` + lista maestra Paso 5.
