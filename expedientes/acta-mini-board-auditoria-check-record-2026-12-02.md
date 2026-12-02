# Acta — Mini board: auditoría de la sección en borrador de `check_current_record_before_asserting`

**Fecha:** 2026-12-02 · **Convoca:** orden de Sergio en llamada («carga tus skills y úsalos»)
**Objeto:** la sección nueva «Verify your own tool and connection state first», marcada BORRADOR EN AUDITORÍA (2026-12-02) en la skill `check_current_record_before_asserting`.
**Falla de origen (2026-12-02):** se afirmó en voz y por escrito que el Chrome de Sergio no estaba disponible («no veo tu Chrome») sin comprobar el estado en vivo, cuando la extensión de Muse sí estaba abierta y una tarea de navegador ya corría dentro de su Chrome; mismo hueco que la falla del 2026-11-25.
**Criterios:** (1) ¿cubre la falla? · (2) ¿contradice alguna regla vigente? · (3) ¿su redacción es operable?
**Miembros votantes:** Gemini · ChatGPT · Muse. Jarvis dirigió y evaluó, fuera del voto.

## Votos

### Gemini — PASA CON AJUSTES (vía API gratuita `custom.gemini-gratis`, modelo gemini-3.5-flash-lite, 2026-12-02 11:48 PT)

1. Sí: cubre directamente la falla al prohibir afirmar la indisponibilidad de un navegador propio sin comprobación en vivo en la sesión actual; evita repetir el error del 2026-12-02 y del 2026-11-25.
2. No contradice ninguna regla vigente; alinea con la doctrina de la casa (conexión dinámica por mensaje; declarar «no verificado» si no se constata).
3. Mayormente operable; una ambigüedad menor: qué constituye exactamente una «real probe call».
**Ajuste propuesto:** aclarar el mecanismo de comprobación en el primer punto, con mecanismos nombrados (metadatos del navegador adjunto al mensaje, latido de la extensión, sonda rápida de navegación/estado).

### ChatGPT — PASA CON AJUSTES (conversación de trabajo «Actualizar skills del repositorio», leyó la skill directa del repositorio y citó la primera línea del borrador; 2026-12-02 12:03 PT)

1. **PASA.** Ataca directamente las dos fallas; exige comprobar el estado en vivo en la misma sesión antes de afirmar; impide convertir un error anterior en negación permanente; sin comprobación obliga a declarar «no verificado». La aplicación literal impide repetir la afirmación categórica sin comprobación.
2. **PASA CON OBSERVACIÓN.** No contradice las reglas vigentes (disponibilidad por mensaje y superficie; reintento independiente de errores anteriores; prohibición de presentar como verificado lo no comprobado). Omite un procedimiento vigente: cuando la extensión no está activa, pedir a Sergio que la active y reintentar en un mensaje nuevo. Omisión operativa, no contradicción.
3. **PASA CON AJUSTES.** Falta cerrar el ciclo de ejecución distinguiendo tres situaciones: extensión activa (comprobar y usar), extensión inactiva (solicitar activación y reintentar en mensaje nuevo), estado imposible de comprobar (declarar «no verificado» especificando qué no pudo comprobarse). El borrador cubre la tercera y prescribe insuficientemente la segunda.
**Ajustes propuestos (redacción exacta):**
1. «- If the extension is inactive or the browser is not attached to the current message, ask Sergio to activate it and retry in a new message.»
2. «- Check the actual live state of the specific tool, browser or extension being discussed. A successful probe confirms only the capability and scope it actually tested; an untested capability remains unverified.»
Dictamen final de ChatGPT: el núcleo es correcto y bloquea la falla original; adoptar con los dos ajustes; no declararlo vigente todavía — el propio borrador exige auditoría del board y prueba en uso real.

### Muse — PASA CON AJUSTES (miembro; evaluación separada de la dirección)

1. **PASA.** El texto nombra el mecanismo exacto de la falla — convertir el error de un intento en una afirmación permanente sobre la capacidad — y lo prohíbe; la comprobación exigida es una llamada a herramienta en la misma sesión, no un juicio.
2. **PASA CON OBSERVACIÓN.** Sin contradicción con las reglas vigentes; converge con la observación de ChatGPT: la sección no recoge el paso de recuperación ya prescrito en la casa (pedir la activación y reintentar con un mensaje nuevo), y sin ese paso el agente puede quedarse en el «no verificado» cuando existe una ruta de cierre.
3. **PASA CON AJUSTES.** Operable en lo negativo (qué no afirmar) y flojo en lo positivo: no dice qué hacer cuando la comprobación muestra la herramienta DISPONIBLE — usarla en el mismo turno, sin reportar un problema que no existe ni esperar otro mensaje. Y el alcance de la sonda debe quedar atado a la superficie comprobada (converge con el ajuste 2 de ChatGPT y con el ajuste de Gemini).

## Consolidación del director (Jarvis, fuera del voto)

**Dictamen de la ronda: PASA CON AJUSTES — 3/3.** Ningún miembro encontró contradicción con reglas vigentes; los tres cubren la falla por el criterio 1.

Ajustes convergentes aplicados al borrador el mismo día (2026-12-02):
1. **Paso de recuperación** (ChatGPT + Muse): línea nueva — si la extensión está inactiva o el navegador no viene adjunto al mensaje, pedir a Sergio que la active y reintentar en un mensaje nuevo.
2. **Alcance de la comprobación** (ChatGPT + Gemini + Muse): línea nueva — se comprueba el estado en vivo de la herramienta concreta en discusión; una sonda exitosa confirma solo la capacidad y el alcance que probó; lo no probado queda no verificado. La redacción de mecanismos de Gemini se adaptó a los términos de las herramientas de la casa (estado del navegador en el mensaje, listado de ventanas/dispositivos, llamada de sondeo real), que el borrador ya nombraba.
3. **Rama positiva** (Muse): línea nueva — si la comprobación muestra la herramienta disponible, se usa en el mismo turno; una disponibilidad verificada no se reporta como problema.

**Estado tras la ronda:** la sección sigue en BORRADOR («borrador auditado») — la auditoría era solo la primera compuerta; su promoción a vigente exige la prueba en uso real, por el flujo de `solucion_permanente_fallas_ia`. La skill con los ajustes quedó publicada en el repositorio y verificada por lectura de vuelta el 2026-12-02.
