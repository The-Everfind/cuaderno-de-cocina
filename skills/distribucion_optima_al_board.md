# Distribución óptima al board — la data llega por el canal más rápido y en los bloques más grandes que cada destino acepta

Pasa data (skills, expedientes, instrucciones) a las IAs del board por el canal óptimo de cada una, con el programa `distribuir.py` calculando el fraccionamiento: repo para las que leen, API para las que tienen conector, y por web la MENOR cantidad de bloques al tope utilizable verificado de cada destino — p. ej. «distribuye esta skill al panel» o «pásale el expediente a las doce». NO usar para el contenido de lo que se distribuye (rige la skill dueña de la pieza) ni para publicar en redes (rige social_publishing_standing_authorization).

## La regla (orden de Sergio, 2026-12-01, llamada: «revises cuál es la manera más óptima de pasarle la data a las inteligencias artificiales… más eficiente y más rápida… verifica a las que no te puedes conectar de manera directa sino web cuál es la máxima capacidad que permiten… y no lo hagas en tantas partes… Crea un skill. Un proceso… un programa que tenga esa info y optimice el proceso»)

Ninguna distribución sale en decenas de partes por defecto: el canal y el tamaño de bloque de cada destino los decide el programa con la tabla de topes verificados, y el fraccionamiento es el mínimo que el tope impone.

## Pasos

1. **Canal primero, en este orden:** (a) API si el destino tiene conector operativo (Cohere — rige su CONNECTOR.md); (b) repositorio si el destino lee «cuaderno-de-cocina» (verificadas en la prueba de lectura: Qwen, Gemini, Claude, DeepSeek, ChatGPT, NotebookLM) — se le manda SOLO el comando «cambié esta skill, actualízala» con la URL, sin texto (rige `propagacion_actualizaciones_skills`); (c) web, solo para quien no lee el repo (Perplexity) o para el alta inicial de un asiento.
2. **El programa fracciona:** `python3 ~/workspace/board-arquitectura/programas/distribuir.py --payload <archivo> --destino <asiento> --salida <carpeta>` entrega el plan (canal, número de bloques, tamaño de cada uno) y los bloques listos para enviar, cada uno con la apertura de optimización única que fija `propagacion_actualizaciones_skills`.
3. **Topes:** los vigentes viven en la tabla de `propagacion_actualizaciones_skills` («Topes utilizables por mensaje») y en la tabla del programa — una sola cifra por destino y canal; si difieren, manda la de la skill y se corrige el programa en la misma corrida.
4. **Destino sin tope verificado:** el tope se determina en el mismo envío (la parte mayor que pasó es la referencia) y el número se graba en la tabla de la skill de propagación y en la del programa en esa misma corrida — nunca se fracciona «por si acaso» por debajo de lo ya probado.
5. **Alta inicial de un asiento:** recibe TODAS las skills completas por su canal óptimo; por web, en los bloques más grandes de su tope — el precedente a no repetir es el paquete partido en 17–20 partes parejas sin mirar el tope (distribuciones del 2026-11-30/12-01).
6. **Actualizaciones:** solo la skill cambiada, completa (rige `propagacion_actualizaciones_skills`); el programa la enruta igual: repo = un comando, API = una llamada, web = un bloque si cabe en el tope.
7. **Ritmo anti-límite:** bloques grandes no autorizan ráfagas: entre envíos a un mismo destino se respeta el ritmo de su plan gratuito (tope de mensajes por sesión manda sobre el tamaño — p. ej. Mistral) y ante la primera señal de límite se detiene y se retoma, sin forzar (rige AGENTS.md).

## Rondas y consultas del board — transporte rápido (mejora, orden de Sergio, 2026-12-01)

La demora de una ronda está en el transporte por sesiones web, no en lo que cada IA tarda en responder (medido el 2026-12-01: Gemini votó en 1 min y ChatGPT en 2 una vez entregado el paquete). Desde la próxima ronda:

1. **API donde exista, web solo donde no haya otra vía:** Gemini tiene conector API conectado (`custom.gemini`) — sus votos y consultas del mini board van por API, no por sesión web. ChatGPT sigue por web (su plan gratuito no tiene API); Muse es interno e instantáneo.
2. **Comando al repo en vez de paquete completo:** a quien lee el repositorio se le manda UNA línea — el comando de leer la skill o el acta en su URL, más las preguntas concretas del voto — por la ruta del programa (`distribuir.py`), no el paquete entero pegado.
3. **Ciclo de vida de la conversación web (Sergio, 2026-12-01):** «no un montón de conversaciones nuevas — usas un chat por una determinada cantidad de tiempo, luego haces otro nuevo y borras el anterior, y así». Las conversaciones no tienen tope de mensajes; lo que se satura es la ventana de contexto — cuánto del historial el modelo puede tener presente — y una conversación saturada pierde fiabilidad porque el contenido antiguo deja de estar visible. Por asiento web: UNA conversación de trabajo por período; al saturarse, se abre la sucesora y se BORRA la anterior. Nunca se acumulan conversaciones. Hecho verificado (2026-12-01): la conversación de auditoría de ChatGPT, cargada con semanas de paquetes, no tomó el mensaje del voto; la sucesora respondió en dos minutos. **Estas optimizaciones viven en el script `distribuir.py`** (vía rápida por asiento y ciclo de conversación impresos en cada plan), para aplicarlas sin gastar tokens razonándolas en cada corrida.

## Límites

- No reemplaza a `propagacion_actualizaciones_skills` (qué se distribuye y la regla repo-primero) ni a `token_efficient_flow` (la ruta barata en general): esta skill fija el canal y el fraccionamiento óptimos por destino, con su programa.
- El programa calcula y prepara; el envío por web lo ejecuta el frente dueño con su sesión y su ritmo — el programa no abre sesiones ni salta la compuerta de skills.
- Ningún bloque supera el tope verificado de su destino aunque el paquete tarde menos en más bloques: el tope es del proveedor, no una preferencia.
