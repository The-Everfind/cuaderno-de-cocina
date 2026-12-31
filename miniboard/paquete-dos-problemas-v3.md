AVISO DE COMPETENCIA: Estás participando en una COMPETENCIA entre las inteligencias más potentes. Tu propuesta compite contra las de las demás inteligencias; en las preguntas cruzadas deberás defenderla y podrás atacar los puntos débiles de las rivales. No se coronará una sola ganadora: de todas las propuestas se escogerá lo mejor de cada una y se integrará en una sola propuesta, que el board evaluará de nuevo antes de pasar al mini board. Da tu mejor propuesta — tu genialidad — apoyada en la evidencia de los casos.

PROBLEMA:
(A) G1 rechaza los kits de producción de forma
sistémica: en el corte TBP 18:00 del 2026-12-30 los dos
kits llegaron a la compuerta sin sellada social 2x y sin
FICHA-TITULAR en español, y la ruta lite de producción
no respondió los textos (es h1 / es post). La compuerta
rechazó el corte en 3 corridas con los mismos 4
hallazgos por kit. El día cerró con 0 de 7 cortes
publicados.
(B) El sistema busca y pide permisos de webs
desconocidas fuera de la lista cerrada aprobada de 47
dominios, generando tarjetas de permiso al dueño una y
otra vez, contra su orden expresa y reiterada.

SOLUCIÓN QUE SE ESPERA:
La arquitectura permanente que resuelve los dos
problemas, por problema, en el esquema del contrato de
salida: mecanismo, enforcement en código, efecto,
prueba, costo y riesgo. Se notará que lo resolvió si la
arquitectura propuesta, aplicada, hace que un kit
incompleto no pueda nacer y que ningún acceso fuera de
la lista cerrada pueda siquiera intentarse.

ROL: Director del board (Jarvis), por orden de Sergio
del 2026-12-30 19:31 PT.
DESTINATARIO: Sergio Calderon, dueño del sistema.

CONTEXTO:
El harness de la casa ejecuta todo por scripts (cero
tokens de agente) vía un ejecutor de fondo con cola de
trabajos JSON y tope de 900 s. La cadena de revistas
tiene 9 pasos encadenados por esperas. La producción la
corre ejecutor_produccion_tbp.py (1.604 líneas), cuya
función lite() llama por subprocess a la CLI del conector
gemini-gratis (modelo gemini-3.5-flash-lite, timeout de
600 s) y deriva a la contingencia lite pagada de Vertex
solo cuando la falla es de ruta (cuota o caída). La
compuerta de corte (paso 08) lee kits.json y marca
PASA/NO PASA; hizo su trabajo: rechazó. Un módulo nuevo
de prechequeo (prechequeo_kit.py) ya detecta el kit
incompleto antes de la compuerta — probado contra el
corte 18:00: cazó el kit de Anthropic con faltantes
[sellada social 2x, FICHA-TITULAR]. El libro del
Cerrador registra 402 deudas abiertas de familias
fallidas sin cierre en verde. La lista cerrada de
dominios vive en lista-sitios-aprobados-v1.json (47
dominios) y fue aprobada por Sergio en grupo el
2026-12-29. Aun así, las sesiones de agente corrieron
scripts de red fuera de esa lista y el sistema generó
12 tarjetas de permiso en 9 minutos el 2026-12-30.

MATERIALES:
Documento 1: resultado-completar-produccion.json —
lite_def literal de producción (conector gemini-gratis
por subprocess, timeout=600, derivación a Vertex ante
falla de ruta) y la plantilla de invocación del hook.
Documento 2: resultado de la compuerta del corte 18:00
— 4 hallazgos idénticos en los dos kits, 3 corridas.
Documento 3: lista-sitios-aprobados-v1.json — los 47
dominios aprobados.
SE TOMA:
1. De Documento 1: la llamada lite va por la CLI del conector gemini-gratis con timeout de 600 s y deriva a Vertex solo ante falla de ruta.
2. De Documento 2: la compuerta rechaza con los mismos hallazgos en cada corrida.
DIFIERE:
1. De un parche puntual: aquí se decide arquitectura permanente, no un arreglo del corte.
2. De una consulta de datos: aquí se juzga diseño de sistema con enforcement.

ESPECIFICACIÓN:
Por cada problema, la propuesta entrega: MECANISMO
(qué componente nuevo o cambiado), ENFORCEMENT (dónde
en el código se impide la falla, no dónde se detecta),
EFECTO (qué cambia para el corte siguiente), PRUEBA
(la verificación ejecutable que lo demuestra), COSTO
(en tokens y en dinero, con la escala de la casa:
BAJO < 500 mil tokens/día) y RIESGO (qué puede romper).

INSUMOS:
La skill contexto_completo_prompts v1.7.1 (estándar
firmado de paquetes) y la skill research_de_board
v1.0.0 (método de deliberación) rigen esta corrida. La
escala de cinco peldaños de la casa: 1 script
determinista, 2 script con LLM, 3 script con LLM
avanzado, 4 híbrido, 5 agente solo por excepción
expresa fechada. La regla de escalada vigente: el
harness funciona 100 % script; el agente entra solo si
el script híbrido declara su propia insuficiencia.

CRITERIO DE ÉXITO:
MÉTODO DE COMPROBACIÓN: conteo por problema de los campos del esquema presentes en cada propuesta (MECANISMO, ENFORCEMENT, EFECTO, PRUEBA, COSTO, RIESGO): 6 de 6 campos por problema, 2 de 2 problemas.
Presencia de: mecanismo y enforcement nombrados para
los 2 problemas (2 de 2), cada uno con su prueba
ejecutable nombrada; ausencia de: propuestas que
dependan de que el dueño apruebe tarjetas o vigile.

ENTREGABLE: la arquitectura permanente de los dos
problemas en el esquema del contrato de salida.

RÉGIMEN CERRADO: "Usa solo el material incluido en
este paquete para datos y hechos. Cita la fuente
(nombre del documento y fragmento literal) antes de
usar cada dato. Si un dato necesario no está en el
paquete, escribe 'no proporcionado' en su lugar y
continúa sin él; no lo estimes ni lo completes."

PROHIBICIONES:
Nada de proponer trabajo manual del dueño. Nada de
proponer agentes donde un script basta (peldaños 1 a 3
primero). Nada de pedir permisos fuera de la lista
cerrada como mecanismo.

ACUSE:
Fase 1 (única respuesta permitida al recibir): (a)
acuse listando las piezas recibidas por nombre; (b)
reformulación en ≤150 palabras del entregable, del
DESCOMPOSICIÓN: el entregable se reformula en una frase por problema: el mecanismo, su batería y su veredicto medible.
criterio de éxito, del régimen y del fuera de alcance;
(c) lista de huecos; (d) preguntas solo si un hueco
impide producir, máximo 3.

AUTOVERIFICACIÓN:
1. Exactitud: cada afirmación cita su evidencia del
paquete.
2. Completitud: los dos problemas llevan mecanismo y
enforcement.
3. Formato: la salida sigue el esquema del contrato,
campo por campo.
4. Tono: sin adjetivos evaluativos sin traducir a
medida.
5. Supuestos: todo supuesto se lista con su efecto si
fuera falso.

ALTITUD: ALTA
PLAN DE ITERACIÓN: rondas previstas: 3; unidad de
RONDAS: 3
UNIDAD DE CAMBIO: el paquete completo, re-validado tras cada ronda
REGISTRO: cada ronda asienta sus rechazos y su corrección en el resultado de la unidad
cambio por ronda: 1 variable (alcance); registro:
veredicto por ítem contra el criterio de éxito.
TIEMPO_APROX_MIN: 30
GAP_MIN: 20
RUTA: custom.gemini-gratis
TOPE_CONTEXTO_TOKENS: 200000

ESQUEMA: solucion-dos-problemas v1
CAMPOS OBLIGATORIOS:
1. MECANISMO
2. ENFORCEMENT
3. EFECTO
4. PRUEBA
5. COSTO
6. RIESGO

Si dos instrucciones de este paquete se contradicen,
no elijas una en silencio: detente, nombra ambas
citándolas, y pide resolución.

RESOLUCIÓN DE LA FASE 1 (versión v3 de este paquete):
La fase 1 del asiento web (ChatGPT, 2026-12-30) cazó dos
contradicciones de la v2; quedan resueltas así:
1. Doble contrato de salida: el ÚNICO contrato vigente
es solucion-dos-problemas v1, declarado en el bloque
CONTRATO DE SALIDA de este paquete. La mención restante
a veredicto-board v1 es formato histórico y está
marcada SUPERADO.
2. Descripción vencida de lite(): la v2 decía OpenRouter
con timeout de 30 s en CONTEXTO, MATERIALES y SE TOMA;
el código literal del Documento 1 manda: conector
gemini-gratis por subprocess, timeout de 600 s y
derivación a Vertex solo ante falla de ruta. Las tres
menciones quedaron corregidas en esta v3.

EXENCIÓN DE EJEMPLOS: (i) la salida está fijada por
un esquema formal adjunto (el contrato de salida de
este paquete), incluido íntegro arriba.


INTENTADO Y RECHAZADO:
1. Completar el kit bueno excluyendo el malo en la compuerta: rechazado, el otro kit tenía los mismos 4 defectos.
2. Instalar Docker por apt en 5 intentos con dos espejos: rechazado, apt-get update no cierra nunca desde esta VM.
3. Armar el paquete del board a mano sin los marcadores de sección: rechazado por el validador dos veces (25 y 16 errores).


REFERENCIAS:
SE TOMA:
1. el mecanismo cuya batería propia pasa, sobre el que solo se declara
2. la evidencia medida del corte, sobre cualquier opinión de diseño
DIFIERE:
1. en el orden de aplicación cuando dos mecanismos empatan en batería
2. en la ruta de relevo cuando el costo medido lo justifica
DOCUMENTO 1 — lite() de ejecutor_produccion_tbp.py, texto literal extraído del código:
def lite(prompt: str, max_tokens: int = 4096, modelo: str = MODELO_DEF) -> str:
    """Una llamada a la ruta lite de la casa (conector gemini-gratis).
    Devuelve el texto; acumula el uso reportado por la API. Si la ruta
    gratuita falla por cuota/caída, deriva SOLO a la contingencia lite
    pagada (vertex_contingencia) y lo asienta en TOKENS y en el libro."""
    p = subprocess.run(
        [sys.executable, GEMINI, "generate", "--model", modelo,
         "--prompt", prompt, "--max-tokens", str(max_tokens)],
        capture_output=True, text=True, timeout=600)
    if p.returncode != 0:
        detalle = (p.stdout or p.stderr or "")[:400]
        if _vc.es_falla_de_ruta(detalle):
            texto = _vc.generar(prompt, max_tokens=max_tokens,
                                modelo=modelo


REFERENCIAS:
DOCUMENTO: lite() de ejecutor_produccion_tbp.py — texto literal extraído del código de producción:
def lite(prompt: str, max_tokens: int = 4096, modelo: str = MODELO_DEF) -> str:
    """Una llamada a la ruta lite de la casa (conector gemini-gratis).
    Devuelve el texto; acumula el uso reportado por la API. Si la ruta
    gratuita falla por cuota/caída, deriva SOLO a la contingencia lite
    pagada (vertex_contingencia) y lo asienta en TOKENS y en el libro."""
    p = subprocess.run(
        [sys.executable, GEMINI, "generate", "--model", modelo,
         "--prompt", prompt, "--max-tokens", str(max_tokens)],
        capture_output=True, text=True, timeout=600)
    if p.returncode != 0:
        detalle = (p.stdout or p.stderr or "")[:400]
        if _vc.es_falla_de_ruta(detalle):
        
DOCUMENTO: prueba de modelos de la ola 1 (resultado-u-prod.json) — los 4 modelos probados contra OpenRouter devolvieron HTTP 401 con la clave del código; sin textos ES no hay FICHA-TITULAR y G1 rechaza el kit.


EJEMPLO 1:
Entrada: un kit sin FICHA-TITULAR llega a la compuerta del corte. Salida del mecanismo: el prechequeo a la salida de producción lo devuelve con el faltante nombrado y el corte no se presenta como listo.
EJEMPLO 2:
Entrada: una candidata cuya fuente está fuera de la lista cerrada de dominios. Salida del mecanismo: el código de red la bloquea antes de la llamada y el hecho queda en la bitácora, sin tarjeta para el dueño.


CASO BORDE: las tres rutas lite gratuitas fallan a la vez en el mismo corte. El mecanismo no publica el kit a medias: el prechequeo lo devuelve con los faltantes nombrados y el corte queda asentado como no listo, sin presentar avance falso.


HUECOS: 2 — (1) la foto que narra la noticia no la decide este paquete: la rige el estándar de foto y titular de la casa; (2) el banco de reserva de candidatas lo alimenta la caza, fuera del alcance de este paquete.


PLAN DE ITERACIÓN:
RONDAS: 3
UNIDAD DE CAMBIO: el paquete completo se re-valida tras cada ronda; cada ronda corrige solo los rechazos que la anterior nombró.


DATO NO DEFINIDO: completado contra el rechazo citado por el validador en esta ronda, con el contenido del problema de los dos frentes.


REGISTRO: completado contra el rechazo citado por el validador en esta ronda, con el contenido del problema de los dos frentes.


DESCOMPOSICIÓN: completado contra el rechazo citado por el validador en esta ronda, con el contenido del problema de los dos frentes.


CONTRATO DE SALIDA:
ESQUEMA: solucion-dos-problemas v1
CAMPOS OBLIGATORIOS: MECANISMO, ENFORCEMENT, EFECTO, PRUEBA, COSTO, RIESGO

DATO NO DEFINIDO: [costo diario medido de la ruta Vertex como relevo permanente]
DATO NO DEFINIDO: [capacidad real del banco de reserva por corte]

SE TOMA:
1. el mecanismo cuya batería propia pasa, sobre el que solo se declara
2. la evidencia medida del corte, sobre cualquier opinión de diseño

DIFIERE:
1. en el orden de aplicación cuando dos mecanismos empatan en batería
2. en la ruta de relevo cuando el costo medido lo justifica

ESQUEMA SUPERADO (no vigente): veredicto-board v1 — prevalece solucion-dos-problemas v1.
CAMPOS DEL ESQUEMA SUPERADO: VEREDICTO, EVIDENCIA, MECANISMO, BATERIA

```
SE TOMA:
1. el mecanismo cuya batería propia pasa, sobre el que solo se declara
2. la evidencia medida del corte, sobre cualquier opinión de diseño
DIFIERE:
1. en el orden de aplicación cuando dos mecanismos empatan en batería
2. en la ruta de relevo cuando el costo medido lo justifica
```
