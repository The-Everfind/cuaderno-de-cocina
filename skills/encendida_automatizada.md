# Encendida automatizada de Pyme IO — alta autoservicio, tutores y manuales por módulo

Skill rectora del Frente B: el diseño afinado por el board completo (acta `acta-board-despliegue-automatizado-2026-12-02.md`, ENTRA CON CAMBIOS) para que una empresa nueva pase de la compra a estar operando **sin ningún humano del proveedor** — p. ej. «construye la encendida», «¿cómo se da de alta una empresa nueva?», «agrega el tutor del módulo X». NO usar para la operación diaria de una empresa ya encendida (rige el manual de cada módulo) ni para migraciones entre proveedores (rige `migracion_pyme_io`). La metodología de `seguridad_procesos_criticos` es el piso, no el techo.

## La regla

- Orden de Sergio (2026-12-02): primera encendida AUTOMATIZADA Y AUTOSERVICIO — el cliente entra, compra, agrega módulos y queda listo para funcionar; del lado del proveedor NO hay humano que autorice nada, salvo la lista cerrada de lo extremadamente crítico (dinero/fondos, credenciales/seguridad, exposición legal, salud, pérdida irreversible, plazo duro con daño equivalente).
- Secuencia fijada por Sergio: investigación → board completo → ESTA SKILL → mini board → ejecutar. Ninguna pieza se construye sin su paso por esta secuencia.
- Arquitectura: MONOLITO MODULAR (veredicto del board: mantener; prohibido migrar a un contenedor por módulo). La encendida vive en la API única, particionada por `company_id` como todo el sistema.
- LÍMITE DURO: simplificar = presentar y guiar mejor lo existente, NUNCA eliminar un paso necesario ni reducir potencia. Ningún cambio de amigabilidad quita validaciones, datos requeridos ni controles.
- Costo $0: sin gestor de secretos externo ni servicios pagos; las credenciales viven en la configuración protegida del servidor por empresa.

## El flujo de encendida (EX-A06)

Compra → módulos elegidos → empresa creada y AISLADA → identidad verificada → PIN propio → tutor de apertura → producción. Siete pasos con acta (heredados de la spec de primera encendida, con el operador humano REEMPLAZADO por automatización):

1. **Alta y repositorio:** alta como componente de código no interactivo; unicidad fiscal verificada ANTES de crear nada (choque de documento fiscal = bloqueo automático y alerta, jamás un humano decidiendo). Bitácora desde el minuto cero: el alta es el primer asiento.
2. **Identidad del dueño:** canal independiente del comercial. Liveness con **máx. 3 reintentos guiados**; si falla, **alternativa documental AUTOMATIZADA** (validación por reglas deterministas, sin operador humano). El sistema NO guarda el documento: guarda solo su hash, el método, quién/cómo verificó y cuándo. Sin identidad verificada no hay paso 3. La elección del proveedor de liveness es un paso previo declarado: el flujo y el registro se construyen completos con un adaptador por reglas; el proveedor externo se enchufa sin rediseñar.
3. **Primer usuario (gerente) y Token de Activación Temporal (TAT):** el sistema genera el TAT de un solo uso (caducidad 24 h, solo vive su hash) y lo entrega FUERA DE BANDA al canal verificado en el paso 2. Nadie del proveedor conoce ni introduce el PIN jamás.
4. **Primer ingreso y PIN propio:** con el TAT, el gerente fija SU PIN antes de ver cualquier otra pantalla; el TAT muere al usarse. Límite de intentos vigente (5 fallos → bloqueo 15 min). Fortaleza del PIN evaluada al fijarlo (indicador + mensajes con acción correctiva) sin guardar jamás el PIN en claro.
5. **Configuración inicial:** checklist guiado con acta por ítem (datos que el sistema estampa, locales, usuarios y roles con acceso restrictivo por defecto, módulos). Sin checklist completo la empresa queda en estado formal **«En preparación»**: puede configurar y cargar en modo prueba, NO operar.
6. **Carga inicial:** SOLO por el proceso de carga construido (plantilla → mapeo → prueba → cuadre → confirmar), con **asistente visual de corrección por celda** en lenguaje simple (qué celda falló, qué significa, cómo se arregla) sobre la descarga de solo-rechazadas que ya existe.
7. **Primer respaldo verificado:** respaldo cifrado + restauración de prueba verificada por hashes. Sin restauración verificada, la encendida NO se declara completa.

**Validación de salto crítico:** ningún paso vital se omite en silencio. Identidad verificada y PIN propio NO son saltables (son la identidad misma). Los demás pasos vitales solo se saltan con **aceptación expresa del riesgo del gerente, registrada en bitácora** con el detalle de lo omitido; la empresa queda marcada con la aceptación visible en su estado.

**Acta de encendida:** al completar, el sistema emite el acta por empresa con las 7 evidencias (alta, identidad, entrega, fijación de PIN, configuración, cargas con manifiestos, respaldo restaurado) — es el documento auditable por el board.

## Recuperador de altas abandonadas (hallazgo 1 del board)

Escalonado, automático, sin humanos:
- **30 min** de inactividad → aviso discreto al canal verificado con enlace de **reanudación de un solo uso**.
- **24 h** → aviso formal.
- **48 h** → el alta queda «pendiente»: **sin cobro recurrente** y con **reembolso/reversión automática** registrada. Ningún cobro corre contra un servicio no encendido.

## Recuperación de cuenta / reset de PIN (hallazgo 2)

Enlace de un solo uso al canal verificado (caducidad corta, solo hash en el servidor) + **re-verificación de identidad** (el hash del documento presentado debe coincidir con el registrado en la verificación original) antes de fijar el PIN nuevo. Al resetear: todas las sesiones de ese usuario se revocan y el contador de intentos se reinicia. Todo queda en bitácora.

## Módulos: clic único y estado «En preparación / tutor activo» (hallazgo 4)

- Acoplar un módulo es UN clic: con ese clic quedan listos el manifiesto del módulo, su consumo de datos entre módulos y sus conectores que no requieren credencial del cliente.
- Si falta un dato o una credencial que solo el cliente posee, el módulo queda en estado formal **«En preparación / tutor activo»**: visible como tal, con su tutor activo guiando SOLO lo que falta, y **captura guiada in-situ** de la credencial, que se guarda en la configuración protegida del servidor por empresa (al leerla, el sistema solo declara «configurada» y su fecha — nunca devuelve el valor).
- Un módulo «En preparación» no opera; no se declara listo hasta completar sus faltantes (límite duro: nada de datos de ejemplo ni convertir bloqueos en advertencias).

## Tutores y manuales (EX-A05)

- **Tutor de apertura:** arranca en la BASE (presentación del programa), no modal, ≤5 pasos, checklist que se marca con EVENTOS REALES, con «paso N de M», Saltar/Salir siempre visibles, estado por usuario. Al terminar la apertura, el tutor desaparece y empieza producción.
- **Tutor por módulo:** cada módulo tiene el suyo; se ofrece en el primer uso de CADA usuario (aunque la empresa lo haya estrenado meses antes y aunque el módulo se acople 6 meses después). Repetible a pedido («Repetir la parte» / repetir el tutor). El rechazo («saltar») es estado persistente: el tutor NUNCA reaparece solo tras ser saltado.
- **Manual por módulo:** botón permanente dentro de cada módulo que abre SU manual sin abandonar la pantalla de trabajo. Contenido fijo por módulo: qué hace · qué datos se ingresan y dónde se consiguen · qué validaciones aplica · qué conectividad necesita y dónde se consigue. Con **buscador por tarea** e índice de tareas («cómo hago X»).
- **Versionado conjunto (compuerta de construcción):** módulo + manual + tutor comparten versión; todo cambio de pantalla o validación actualiza manual y tutor en la misma entrega. El manual muestra su **fecha de revisión** visible. Ningún módulo se considera cerrado sin su manual y su tutor.
- **Métrica de calidad:** tutor con finalización < 60 % = defecto a rediseñar, igual que un bug. La finalización se mide por módulo y por usuario desde los eventos reales.
- **Apertura progresiva:** el menú se revela conforme el tutor de apertura avanza, SIN bloquear navegación ni funciones (nada de asistente obligatorio), con **indicador de progreso general** de la encendida visible.

## Fricción cero y accesibilidad (hallazgos 8, 10, 11, 12)

- Enlace de activación con **countdown visible** y botón de **re-enviar**; toggle de visibilidad al fijar el PIN; errores **específicos con acción correctiva** (qué pasó + qué hacer), nunca códigos crudos; progreso de respaldo/restauración en lenguaje llano, sin registros técnicos.
- **Tooltips de ayuda contextual** en los campos críticos, servidos desde un catálogo único (la ayuda vive donde está el trabajo).
- **Accesibilidad básica** (contraste, focos visibles, textos alternativos, navegación por teclado en el flujo de alta) y **paso de comprensión de términos en lenguaje simple** antes de producir: el gerente confirma que entiende los términos clave (glosario en lenguaje simple servido por el sistema).
- **Fallback de conectividad:** cola de sincronización para conectores de escritorio (las móviles ya la tienen): lo que no se puede enviar queda encolado por empresa y se drena al volver la conexión, con su estado visible.

## Observabilidad por módulo (hallazgo 7)

Métricas por módulo lógico (peticiones, errores, uso por empresa) registradas por la propia API al atender cada ruta, consultables por el gerente: alimentan la métrica de tutores y la futura decisión de escalar a un anfitrión mayor sin rediseño (híbrido blando del veredicto de arquitectura).

## Decisiones de implementación de seguridad (mini board de esta skill: Gemini y Groq, ENTRA CON CAMBIOS, 2026-12-02 — ajustes integrados)

- **D1 · Procesador de abandonos SIN ruta HTTP (ajuste del mini board):** Groq rechazó el secreto compartido global; la resolución del director lo supera eliminando la superficie: el procesador de abandonos es un **script del anfitrión** (mismo patrón que la semilla y los respaldos, corrido por el reloj del anfitrión), con acceso directo al almacén y SIN endpoint HTTP ni secreto alguno. Ninguna operación que cruza empresas se expone por la red.
- **D2 · Tokens de un solo uso:** TAT, reanudación y reset viven SOLO como hash SHA-256, con caducidad y consumo atómico (un uso y mueren); el valor en claro viaja únicamente por el canal verificado del cliente. El canal verificado es el declarado en el alta (correo/notificación, costo $0; ningún SMS pago forma parte del diseño).
- **D3 · Reset de PIN (precisión de Gemini):** el hash del documento vive en el registro de identidad de la empresa (tabla propia, particionada); la comparación del reset es hash contra hash — el documento jamás se almacena ni se persiste en claro en ningún paso.
- **D4 · Credenciales de conectores CIFRADAS en reposo (ajuste del mini board):** viven en el repositorio particionado de la empresa **cifradas** con clave del entorno del servidor (construcción cifrar-y-autenticar con HMAC, solo stdlib); sin clave configurada, la captura responde «no disponible». Ninguna lectura las devuelve: solo presencia y fecha. La bitácora registra solo presencia y fecha, jamás valores.
- **D5 · Identidad sin proveedor elegido (precisión de Gemini):** el adaptador por reglas deterministas es la implementación vigente declarada; cada decisión del adaptador registra en la bitácora append-only la **regla aplicada y el hash del resultado**; enchufar el proveedor de liveness elegido no cambia el flujo ni el registro.
- **D6 · Salto crítico:** identidad y PIN no saltables; el resto, solo con aceptación expresa del gerente registrada en bitácora.

## Cierre y re-revisión

- Cada pieza se construye con su prueba propia en verde y la regresión completa en verde (base vigente + pruebas nuevas).
- El frente se entrega como **«CONSTRUIDO, pendiente de re-revisión del board completo»**: el expediente de cambios va primero al BOARD COMPLETO (módulo por módulo, contra las varas de Sergio: súper potente y súper rápido · seguridad top · benchmark contra lo mejor del mercado · amigable para el cliente sin experiencia con el límite duro intacto); su acta y hallazgos pasan DESPUÉS al MINI BOARD para el filtro final; el cierre exige el pase de ambos, en ese orden. Todo cambio sugerido se construye de inmediato y se re-presenta: el bucle sigue hasta CUMPLE por módulo.
