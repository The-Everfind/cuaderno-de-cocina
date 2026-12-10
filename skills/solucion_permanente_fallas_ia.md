# Solución permanente de fallas de IAs — toda falla verificada termina en skill

**Versión: v1.0.0 — 2026-12-09 (marca agregada en la auditoría total de sistemas, frente B; sin historial de versiones previo en la skill)**

Cuando una IA del panel (Grok, Gemini, ChatGPT, Perplexity, NotebookLM), un árbitro por conector, un subagente o el propio Jarvis falla en un encargo, la falla se corrige UNA vez en la pieza y PARA SIEMPRE en la instrucción: se crea o se enmienda la skill que gobierna esa tarea, con el precedente asentado y el mecanismo que hace cumplir la corrección, y se aplica a la IA que falló y a Jarvis si el mismo fallo le es posible — p. ej. «Grok volvió a inventar evidencia en su dictamen» o «la corrida falló por lo mismo de ayer». NO usar para errores aislados sin riesgo de repetición (un typo único no hace skill) ni para bloqueos externos de cuota o caída de proveedor, que ya rige `provider_quota_contingency_ladder`.

## La regla (orden de Sergio, 2026-11-29)

Ninguna falla de una IA se arregla solo en la pieza. Toda falla detectada y verificada termina en una de estas tres salidas, y el cierre del encargo declara cuál:

1. **Skill nueva** en `~/workspace/custom-skills/`, si ninguna gobierna ese punto.
2. **Enmienda a la skill gobernante**, en su mismo sitio (regla de reemplazo de Sergio: una sola versión vigente por regla; jamás una segunda skill que duplique a la primera).
3. **«Ya cubierto por \<skill\>, sección X»** — si la regla ya existe y lo que falló fue su aplicación: entonces se refuerza el PUNTO DE APLICACIÓN (la plantilla del encargo, el prompt de juez, el checker, la línea de compuerta), porque una regla que vive solo en texto y nadie comprueba vuelve a fallar igual.

## Procedimiento

1. **Detecta y verifica contra el artefacto.** La falla se prueba contra el archivo, la fuente o lo servido antes de declararla — nunca por impresión ni por el resumen de otro agente. Sin evidencia, no hay skill: se registra como sospecha y se vigila. (Conecta con `check_current_record_before_asserting`: impugnar toda certificación que contradiga el artefacto juzgado, palabra por palabra.)
2. **Corrige la pieza primero.** La tarea en curso no espera a la skill: sale bien ahora, y la solución permanente va en el mismo encargo, no «después».
3. **Clasifica la falla para fijar el arreglo en el nivel correcto:**
   - *Instrucción ausente o ambigua* → se escribe o se aclara la regla en la skill gobernante.
   - *Instrucción presente pero no aplicada* → se vuelve comprobable por máquina: checker, línea de compuerta literal, formato estricto. La memoria del modelo no es una compuerta.
   - *Evidencia fabricada o juicio sobre el contexto en vez del artefacto* → capa determinista que sostiene o impugna cada veredicto contra el archivo, más la instrucción correctiva en la plantilla del juez con el precedente citado.
   - *Deriva de formato* (agrupa criterios que deben ir línea por línea, repite el texto en el campo que pide palabras propias) → formato estricto en la plantilla, con un ejemplo correcto y uno incorrecto.
   - *Límite de capacidad o de cuota* → no es skill editorial: entra la escalera de contingencia (`provider_quota_contingency_ladder`) y se asienta ahí.
4. **Escribe la solución con su precedente.** Toda regla nueva o enmendada lleva: la regla en imperativo, el precedente que la funda (fecha, pieza, evidencia) y el mecanismo que la hace cumplir. Sin mecanismo, es un deseo, no una solución.
5. **Aplica a ambos lados.** La corrección entra en el flujo de la IA que falló (su plantilla de encargo, su prompt de juez, su documento de conector) Y en el de Jarvis cuando el mismo fallo le es posible. Pregunta obligada: «¿puedo yo fallar igual?» — si sí, la misma enmienda me cubre.
6. **Distribuye.** Si la skill es del Team IA, se distribuye al panel por el frente de Equipo de IAs en el mismo encargo; sin distribución, la otra IA vuelve a fallar igual en la próxima sesión. Las skills de conectores se enmiendan en su CONNECTOR.md.
7. **Verifica en el próximo encargo real.** La solución se da por buena cuando la falla no se repite en uso real. Si se repite, la enmienda sube de nivel: de texto a comprobación mecánica bloqueante. Nunca se declara «arreglado» por haber escrito el archivo.
8. **Declara en el cierre.** El reporte del encargo donde se detectó la falla cierra con: falla, evidencia, skill creada o enmendada (nombre y sección) y dónde quedó distribuida.

## Precedentes fundacionales (2026-11-28, verificados)

- **Grok fabricó evidencia en el ítem 267**: dictaminó TEXTO-17 PASA citando siglas inexistentes en los archivos y «822 palabras» en un texto de 341. Solución permanente: capa determinista que sostiene cada PASA contra el archivo antes de certificar (`arbitro_universal`; `check_current_record_before_asserting`, impugnación). El PASA sin sustento en el archivo no certifica.
- **Grok juzgó el titular por el contexto, no por el titular (ítem 266)**: certificó «abre con CISA» un titular sin nombre propio. Solución permanente: LA LLAVE en `articulo_excelente` — titular juzgado solo, en frío, con paráfrasis escrita del lector frío (comprobación n.º 13 de verificar_kit.py).
- **Grok repite el titular dentro de su línea formal de lectura en frío** (tres veces en una noche): la plantilla del encargo exige la paráfrasis en palabras propias, con el ejemplo del error.
- **Gemini devolvió 402 y seis corridas murieron contra el mismo muro**: la solución no fue reintentar — fue `provider_quota_contingency_ladder`, la escalera gratuita verificada que rige desde entonces.
- **Un borrador de subagente salió publicado sin revisión (2026-10-24)** y Sergio lo pagó con su nombre: la solución permanente fue la compuerta de revisión editorial personal de Jarvis en AGENTS.md — ningún texto con su nombre sale sin su revisión línea por línea.

## Límites

- No se crean skills por ruido: un fallo único, sin patrón y sin riesgo de repetición creíble, se corrige en la pieza y se anota; la skill nace cuando la repetición es posible o el costo de repetir es alto.
- Ninguna enmienda baja un listón vigente ni relaja una compuerta: la solución permanente arregla la falla, no el estándar.
- Esta skill no reemplaza a `arbitro_universal` (quién juzga, cómo y con qué formato de brief — el de las 4 cajas heredado de la derogada `gauntlet_prompt`): gobierna qué pasa DESPUÉS de que cualquier IA falla — que el fallo no pueda volver a ocurrir igual.
