# Integridad normativa — el corpus de normas, íntegro y sincronizado

Guardián del corpus normativo de la casa: control de versiones del directorio de skills con diff a Sergio en cada cambio, protección byte por byte de las líneas normativas en toda pasada de compresión, verificación de que cada prohibición y cada bloqueante tenga su procedencia escrita (ajuste 17) y búsqueda de referencias desincronizadas entre skills, envoltura, conectores y plantillas — p. ej. «¿quedó alguna copia con la cifra vieja?» o al cerrar una pasada de compresión o una enmienda. NO usar para distribuir cambios al panel (rige `propagacion_actualizaciones_skills`), ni para ejecutar la compresión (rige `compresion_de_instrucciones`), ni para escribir el texto de una skill (rige `escritura_de_skills`): esta skill verifica la integridad; las demás mueven el texto.

## La regla (ajuste 17 del arbitraje, adoptado por Sergio el 2026-11-29; orden de Sergio: «Primero el script y después reactivas lo de la compresión»)

Ningún cambio normativo se cierra sin diff verificable, sin procedencia y sin el corpus sincronizado en el mismo acto. Toda norma lleva su procedencia: **orden de Sergio, con fecha y cita, o propuesta de Jarvis**; una norma de Jarvis no se declara absoluta ni se atribuye a la casa sin una orden de Sergio que la ratifique.

## Pasos

1. **Control de versiones**: cada cambio en `~/workspace/custom-skills/` y en los documentos normativos de `~/workspace/mecanismo-aplicacion/` produce un diff contra la versión anterior; el diff llega a Sergio — ningún cambio normativo es invisible.
2. **Protección de líneas normativas**: paso obligatorio que `compresion_de_instrucciones` invoca antes de toda pasada — el script protege byte por byte toda línea con marcadores normativos (prohibido, nunca, no se, sin, debe, prioridad, manda, bloqueante, identificadores de criterio) y toda línea que termine en dos puntos; si alguna difiere tras la pasada, la pasada se rechaza entera (ajuste 15).
3. **Procedencia**: cada prohibición y cada bloqueante del corpus declara su origen en el texto o en su precedente citado; el que no lo tenga queda marcado como norma sin procedencia y no se invoca como norma de la casa hasta regularizarlo.
4. **Desincronización**: búsqueda de la forma superada (cifras, conteos, nombres de criterio, versiones) en skills, envoltura, `CONNECTOR.md` y plantillas: cero ocurrencias de la forma vieja, o cada ocurrencia queda asentada como pendiente con causa. La propagación a cuerpos de trabajos programados corre por `scheduled_job_rule_sync`; esta skill verifica el corpus documental.
5. **Registro**: cada verificación deja resultado fechado (qué se comparó, qué difirió, qué se corrigió), consumible por la auditoría de los lunes.

## Estado del mecanismo

Norma vigente desde el 2026-11-29. **Estado real (cierre verificado el 2026-11-29, supersede a la redacción «solo diseño / compresión suspendida»):** el script `proteger_lineas_normativas.py` **v2 quedó APROBADO** — defecto invertido, **opción B** (decisión de Sergio; recomendación de Claude) — con **regresión 7/7** sobre la pasada del 2026-11-29, auditoría de Claude cerrada (procedencia obligatoria sin comodín, no-UTF-8 = código 2, exención de narración verificada 27/27) y juicio de Gemini hecho con las normas reubicadas. En consecuencia, la **compresión quedó REACTIVADA solo sobre narración** (secciones declaradas de narración por la lista cerrada de `compresion_de_instrucciones`); fuera de esas secciones toda línea está protegida byte por byte. El control de versiones sigue corriendo por diff y grep ejecutados en el turno. Fuente: `compresion_de_instrucciones` §«Protección de líneas normativas» y cierre de Claude del 2026-11-29 asentado en la memoria del chat «Equipo de IAs».

## Precedentes

- **Falla 1 (2026-11-27)**: derogación unilateral de una norma vigente sin orden de Sergio — su detección por diff es este control.
- **Falla 15 (2026-11-29)**: tras la enmienda a 42/12, la envoltura y los cinco conectores siguieron citando «41 criterios»: dos versiones a la vez.
- **Falla 16 (2026-11-29)**: una pasada de compresión alteró tres normas en una skill y la verificación del propio productor la declaró limpia.

## Límites

- No escribe ni enmienda normas: verifica diffs, procedencia y sincronía; el texto lo producen `escritura_de_skills` y la skill dueña de cada norma.
- No distribuye al panel ni a los conectores: eso lo ejecuta `propagacion_actualizaciones_skills`; esta skill comprueba que no queden copias con la forma vieja.
- No baja el listón de ninguna pasada: una compresión que toca una línea protegida se rechaza, no se negocia.
