# Expediente — auditoría del afinamiento v4 de la compuerta de skills

Fecha: 2026-12-01 · Frente: Equipo de IAs · Tipo: consulta por repositorio

## La falla (n.º 20 del registro de fallas de la compuerta, verificada)

En llamada de voz del 2026-11-30, Sergio preguntó dos veces cuál es el flujo cuando se modifica una skill. Jarvis respondió con el flujo de propagación y omitió el de permanencia (auditoría del board → acuerdo de que soluciona → prueba en uso real → recién ahí permanente, de `solucion_permanente_fallas_ia`). En la misma noche, la enmienda de la pata web en `cola_de_publicacion_verificada` se escribió y se reportó como permanente saltando ese flujo. Sergio tuvo que recordar que la skill existía. La regla estaba escrita: falló su aplicación, no su existencia.

## El borrador a auditar

Sección «Afinamiento v4» en `compuerta_de_skills` (texto vigente en el repositorio): (1) pregunta de flujo = cita de la skill y sección leídas en la sesión, o la respuesta no sale; (2) compuerta de tres estados citables (auditoría · prueba · propagación) antes de declarar cualquier cambio de skill listo, cerrado o permanente — si falta uno, la palabra obligada es «borrador»; (3) el muestreo semanal de los lunes contrasta los cierres de skills contra esos tres estados.

## Lo que se pide al board

1. ¿El afinamiento ataca la causa (aplicación, no existencia) o solo agrega prosa a una compuerta que ya declara honestamente que no es un bloqueo técnico?
2. ¿La compuerta de tres estados es comprobable por un tercero contra el registro, o sigue dependiendo del productor?
3. Veredicto por IA: ADOPTAR / ADOPTAR CON CAMBIOS / RECHAZAR, con los cambios exactos si aplica.
