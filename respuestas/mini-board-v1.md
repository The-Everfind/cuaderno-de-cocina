# Mini board — las más inteligentes (creado 2026-12-01 por orden de Sergio)

**Para qué:** consultas de decisión que necesitan criterio alto sin correr el board entero (que demora). Una pregunta, expediente corto, veredicto rápido.

**Composición EXACTA (precisión de Sergio, llamada 2026-12-01 14:30 PT):**
1. **Gemini** — una de las dos más inteligentes del panel, con cuota amplia verificada.
2. **ChatGPT** — la otra de las dos, con cuota amplia verificada.
3. **Muse** — tercer miembro (el agente de Jarvis dentro del board, con asiento y voto; renombrado por orden de Sergio, 2026-12-01 — antes «Agente Jarvis»).
- **Jarvis director/evaluador** — rol externo mantenido: dirige cada ronda y evalúa las respuestas del mini board; no es un voto más.
- Jarvis (gestor) opera la ronda y asienta el cierre, como en el board completo.

**Principio rector — RAPIDEZ (Sergio, 2026-12-01: «Yo necesito que el mini board sea rápido. Por eso se creó un mini board»):** el mini board existe para decidir rápido, y sus rondas corren SIEMPRE por la vía más rápida de cada asiento — Gemini por su API gratuita (viva desde el 2026-12-01; segundos), Muse interno (instantáneo) y ChatGPT por web con el comando de una línea al repo en su única conversación de trabajo vigente (medido: 2 min). Si una pata se degrada, rige la escalera de reemplazo en la misma ronda — el mini board no espera a nadie.

**Evidencia de la selección (inteligencia primero, con el filtro de créditos de Sergio):**
- **Gemini** — inteligencia de buque insignia (investigación y contraste del board; titular ya en la consulta inaugural de hoy). Cuota: la más holgada de los originales en el ranking de uso libre verificado de la casa — 17 partes + varias consultas el mismo día sin tope; su cuenta web figura Pro vía Google AI Pro. Ruta: web.
- **ChatGPT** — inteligencia de buque insignia (auditoría adversarial del board; firmante suplente del JCES; rondas R1–R3). Cuota: sostuvo su distribución completa 18/18 y varias rondas el mismo día sin parada dura; sus topes del plan gratuito son de ventana y de adjuntos (su distribución exigió 3 chats nuevos), no un agotamiento en pocas llamadas. Ruta: web.
- **Fuera por el filtro de créditos:** Claude — inteligencia alta, pero su plan gratuito tocó tope tras pocas tandas el 2026-11-30 y quedó fuera ~5 h (hoy, ventana hasta las 14:40 PT): es el caso exacto que el filtro excluye. Kimi — congestión recurrente verificada (último recurso en la regla de niveles; dada de baja el 2026-11-30 por esto): su cuota no es efectivamente amplia.
- **Siguiente en la línea del filtro (no es miembro):** DeepSeek — la mayor capacidad libre verificada del ranking (sin tope alcanzado, textos largos por tanda); entra solo si un titular cae y Sergio o la escalera de contingencia lo activa.

**Acceso al repositorio «cuaderno-de-cocina» (requisito mantenido, verificado por miembro con cita de archivo y línea):**
- El mini board como cuerpo lee del repositorio como fuente vigente en sus deliberaciones, igual que el board completo: expediente en el repo + lectura citada.
- **Muse: ACCESO DIRECTO REAL, sin web** — conector de GitHub (API/MCP): lectura completa de `expedientes/prueba-lectura-2026-11-30.md` ejecutada hoy por esa vía (SHA del archivo: 3f816d32…).
- **Gemini y ChatGPT: lectura propia del repo verificada con cita** — ambos leyeron el expediente directo del repositorio y citaron la frase ancla en la línea 13 (prueba de lectura del 2026-11-30, verificada de nuevo el 2026-12-01 en el aviso de skills). Su ruta es la web de su chat; la casa no tiene conector de API operativo de ninguno de los dos (el de Gemini pago está fuera de flujo por orden de Sergio), así que no se les declara acceso por conector: se registra tal cual.

**Protocolo:**
1. Expediente corto: pregunta única + restricciones duras + evidencia mínima. Nada de paquetes de skills.
2. Respuestas telegráficas: veredicto + 3 razones máximo.
3. Cierre: convergencia 2/2 manda; si hay desacuerdo, desempata Jarvis y lo asienta.
4. El resultado se aplica en el acto y queda registrado en este frente.

**Consulta inaugural (2026-12-01):** la solución para que Jarvis tenga un Chrome con la sesión de Sergio siempre grabada («como si estuvieras en mi PC»): perfil persistente en el navegador de nube vs. contenedor/VM propia vs. Chrome real de su Mac por extensión. Restricciones duras: en la nube la sesión de Sergio SÍ autenticó pero Cloudflare bloqueó el envío en Copilot (30-nov y 01-dic); en la VM no hay /dev/kvm ni Docker instalado; la extensión de su Mac existe pero se desconecta; costo $0.

**Veredicto inaugural — convergencia 2/2 (ChatGPT + Gemini, 2026-12-01 14:01–14:03 PT): C principal, A respaldo, B descartada.**
- C: el Chrome real de su Mac aporta IP residencial, huella real y sesión nativa — es la única ruta que ataca la causa del bloqueo de Cloudflare. $0, ya instalado.
- A: el perfil persistente de la nube cubre todo lo que no tiene verificación dura, y respalda cuando la extensión se desconecta.
- B: inviable (sin KVM ni Docker) e inútil: seguiría saliendo por IP de nube con la misma huella.
- Nota de red (dictamen de Jarvis, misma fecha): una red virtual propia dentro de la VM no enmascara — la salida pública seguiría siendo IP de centro de datos, que es justamente la señal que Cloudflare desconfía. El único «enmascarado» real es salir por la red de su casa: su Chrome por extensión (ruta C) o un nodo de salida en su propia máquina; ambas dependen de que su equipo esté encendido.

## Proceso de envío de rondas — mejora (orden de Sergio, 2026-12-01 15:26 PT)

Pregunta origen: «lo que demora es enviarle el requerimiento — ¿no se puede mejorar ese proceso?». La demora está en el transporte por sesiones web, no en la respuesta (Gemini votó en 1 min y ChatGPT en 2 una vez entregado el paquete, ronda del diseño de cinco principales). Desde la próxima ronda, sin esperar nueva orden:

1. **API donde exista, web solo donde no haya otra vía:** los votos y consultas del mini board de Gemini van por API GRATUITA — conector `custom.gemini-gratis`, **ACTIVO y verificado el 2026-12-01** (construido ese día: Sergio capturó la llave del proyecto gratuito en la página segura del conector; `models` devuelve 50 modelos y `generate` con gemini-3.5-flash-lite respondió la frase exacta de prueba; el material largo va por el repo y rige el cuidado de cuota — ante un 429, comando al repo sin reintentar). El conector `custom.gemini` (pago) sigue fuera del flujo. Notas operativas: gemini-2.5-flash-lite da 404 con esta llave; max-tokens ≥300 en modelos que piensan. ChatGPT sigue por web (su plan gratuito no tiene API); Muse es interno e instantáneo.
2. **Comando al repo en vez de paquete completo:** a quien lee el repositorio se le manda UNA línea — el comando de leer la skill o el acta en su URL, más las preguntas concretas del voto — por la ruta de `distribuir.py`, no el paquete entero pegado.
3. **Ciclo de vida de la conversación web (modelo de Sergio, 2026-12-01):** las conversaciones no tienen tope de mensajes; lo que se satura es la ventana de contexto — cuánto del historial el modelo puede tener presente — y una conversación saturada pierde fiabilidad porque el contenido antiguo deja de estar visible. Por asiento web: UNA sola conversación de trabajo por período; al saturarse el contexto se abre la sucesora y se BORRA la anterior — nunca se acumulan conversaciones. Hecho verificado (ronda del 2026-12-01): la conversación de auditoría de ChatGPT, cargada con semanas de paquetes, no tomó el mensaje del voto; la sucesora respondió en dos minutos. Las optimizaciones de velocidad viven en el script `distribuir.py` (vía rápida por asiento y ciclo de conversación impresos en cada plan): el plan del script manda en cada corrida, sin gastar tokens razonándolas.

Asentado también en el flujo de distribución (skill `distribucion_optima_al_board`, sección «Rondas y consultas del board — transporte rápido»).
