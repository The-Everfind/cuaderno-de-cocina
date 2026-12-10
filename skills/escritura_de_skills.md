# Escritura de skills — la forma más eficiente de escribir instrucciones de skills

**Versión: v1.0.0 — 2026-12-09 (marca agregada en la auditoría total de sistemas, frente B; sin historial de versiones previo en la skill)**

Toda skill de la casa se escribe, se enmienda y se revisa con esta receta — se activa CADA VEZ que Sergio ordena una skill o que un encargo crea, toca o evalúa el texto de una skill, sin que él tenga que pedirla — p. ej. «créame una skill para esto» o «esa skill quedó larga, reescríbela». NO usar para escribir documentos, prompts de encargo ni textos para Sergio (rigen sus formatos y el brief de seis bloques del anexo «Flujo de entrega» de `compuerta_de_skills`, heredado de la derogada `aplicar_lista_siempre`): esta receta gobierna solo el texto de las skills.

## La regla (orden de Sergio, 2026-11-29: «usa eso como skill, intégralo cada vez que te diga un skill»)

La forma más eficiente de escribir una skill es el menor texto que opera igual, con la descripción haciendo el trabajo de activación: una skill bien escrita se invoca sola en el momento correcto, manda conductas verificables y no carga ni una línea que no cambie una conducta.

## La receta (8 puntos)

1. **La descripción activa.** Una frase con tres datos: qué hace la skill, cuándo SÍ se usa y cuándo NO — máximo 1.024 caracteres, con un ejemplo de activación y uno de no-activación. Si la descripción falla, la skill se invoca mal o no se invoca.
2. **El cuerpo en tres bloques, en orden: regla → pasos → límites.** La regla en una línea, con su orden y su fecha. Los pasos numerados, una idea por línea, sin prosa conectiva. Los límites al final: qué no reemplaza, qué no toca, qué queda fuera.
3. **Clasifica antes de escribir.** Cada bloque es norma (manda una conducta), dato (cifra, fecha, límite), precedente (fundamenta la norma) o narración (cuenta sin mandar). Entran los tres primeros; la narración no entra, y el precedente entra en una línea solo si fundamenta una norma viva.
4. **Cita, no reimprimas.** Lo que ya vive en otra skill o en un documento canónico se cita por su nombre o su ruta, nunca se copia: cada copia es un duplicado futuro que habrá que reconciliar (precedente: el «41 criterios» que sobrevivió en cinco conectores tras la enmienda 42/12).
5. **Lo determinista va en script, no en prosa.** Conteos, verificaciones mecánicas y compuertas comprobables se escriben como script o como comprobación numerada, no como párrafo que un modelo interpreta a su manera.
6. **Las órdenes de Sergio que fijan una regla quedan VERBATIM.** Nunca parafraseadas: la cita textual es la norma; la redacción de Jarvis es solo el andamiaje.
7. **La prueba es la operatividad, no el tamaño.** Lista de ida y vuelta: cada conducta de la versión anterior tiene su línea en la nueva; si falta una, no es eficiencia, es pérdida, y se restaura. Toda skill nueva o tocada pasa su test de activación fechado en `~/workspace/mecanismo-aplicacion/pruebas-activacion-skills.md`.
8. **Reemplazo en el mismo sitio y propagación en el mismo acto.** La versión nueva sustituye a la vieja en su archivo — una sola versión vigente por regla — y se distribuye al panel y a los conectores en la misma pasada, por `propagacion_actualizaciones_skills`.

## Desduplicación y contradicciones — paso previo obligatorio (Sergio, 2026-12-04)

- ANTES de crear una skill: correr `dedupe_check.py` (esta carpeta) con el nombre y el tema propuestos. Exit 1 = ya existe una skill candidata del mismo tema: NO se crea otra — se enmienda la existente (reemplazo en el mismo sitio, punto 8).
- Revisión de contradicciones en el mismo acto: la regla nueva se contrasta contra las skills rectoras del dominio; si contradice una vigente, manda la orden más reciente de Sergio y el conflicto + su resolución quedan escritos en la skill enmendada.
- Sin la corrida del script registrada, la creación no arranca.

## Compuerta de edición — TODA auto-modificación del sistema (adoptada el 2026-12-06)

Protocolo de Fan et al. (arXiv:2611.21885) — se adopta SOLO el protocolo, no la técnica (acta de adopción de papers n.º 1, punto 3; aprobada por Sergio). Extiende el punto 7 de la receta más allá de las skills:

- **Toda auto-modificación del sistema — skills, reglas y memoria operativa — se prueba ANTES de quedar vigente, y solo se conserva si la prueba pasa.** Una modificación sin prueba, o con la prueba fallida, no entra en vigor: se descarta o se corrige y se reprueba.
- La prueba es la que rige en cada dominio (en skills: el test de activación y el set de cuatro casos de esta receta; en reglas y memoria: la verificación contra la fuente y la lectura de vuelta).
- Ninguna modificación se declara vigente por haber sido escrita: vigente = escrita + probada + verificada por lectura de vuelta.

## Procedencia de toda norma (ajuste 17, 2026-11-29)

Toda norma lleva su procedencia escrita: **orden de Sergio, con fecha y cita**, o **propuesta de Jarvis**. Una norma de Jarvis no se declara absoluta ni se atribuye a la casa sin una orden de Sergio que la ratifique. Al escribir o enmendar una skill, cada prohibición y cada bloqueante queda con su procedencia en el texto o en su precedente citado; `integridad_normativa` verifica que ninguna prohibición ni bloqueante quede sin procedencia. (Origen: el «prohibido absoluto» de FOTO-04 figuraba como norma de la casa sin orden de Sergio que lo fijara — Sergio: «Ese no he sido yo».)

## Integración permanente

- Todo encargo de skill — crear, enmendar, reescribir, auditar — corre esta receta ANTES de tocar el texto y la cierra con los puntos 7 y 8.
- **Set fijo de conducta** (destilado de «Smarter with AI — 12 Claude Cheat Sheets», pág. 4, aplicado por orden de Sergio, 2026-11-29): toda skill nueva o enmendada se prueba con cuatro casos — limpio, desordenado, incompleto y contradictorio — y el set se re-corre tras cada cambio de su texto; un caso que exponga una conversión de sugerencia en compromiso o un dueño asignado sin confirmar reprueba el texto de la skill, no el caso.
- La pasada de compresión sobre textos ya escritos la ejecuta `compresion_de_instrucciones`, que es el punto 3 y el punto 7 de esta receta aplicados a lo existente; la autoría de texto nuevo es de esta skill.
- La ingeniería de instrucciones de encargos (spec y brief) sigue en `compuerta_de_skills` (anexo «Flujo de entrega», heredado de la derogada `aplicar_lista_siempre`); su nota de autoría de skills apunta aquí.

## Precedentes

Los precedentes íntegros (la compresión total corregida el 2026-11-30 y la base vieja en los cinco conectores, 2026-11-29) viven en `anexos/precedentes.md` de esta skill; el segundo vive además en `propagacion_actualizaciones_skills` §Precedentes.
## Límites

- No reemplaza a `compresion_de_instrucciones` (la pasada sobre lo existente) ni a `propagacion_actualizaciones_skills` (la distribución): esta skill fija la FORMA de escribir; aquellas ejecutan su parte y se citan, no se duplican.
- Ninguna eficiencia de forma baja un listón, borra un precedente fundacional ni suaviza una prohibición.
- La receta no se aplica a los textos que Sergio lee: documentos, propuestas y traducciones rigen por sus formatos de entrega.
