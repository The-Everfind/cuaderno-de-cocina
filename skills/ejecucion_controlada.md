# DEROGADA — ejecucion_controlada (2026-12-07)

**DEROGADA el 2026-12-07 — fusionada en `compuerta_de_skills` (tarea 230, Flujo Delta v1.0.0). NO INVOCAR.** Esta copia del repositorio queda solo como registro histórico; el texto original se conserva intacto debajo.

---

# Ejecución controlada — las obligaciones críticas como precondiciones, no como recuerdos

Arquitectura adoptada por el board para las operaciones críticas de Jarvis: registro de contratos generado por script, compuertas por herramienta que imponen las precondiciones, cola de salida con autorización fresca ligada al artefacto, monitor de evidencia sobre fuentes que Jarvis no escribe y auditor independiente selectivo — p. ej. «¿esto ya tiene compuerta o es solo una skill de texto?» o «¿qué cobertura real tiene esta superficie?». NO usar para juzgar piezas (rige `arbitro_universal`) ni para correr la metodología entre IAs (rige `auditoria_cruzada_entre_ias`).

## La regla (convergencia del board, 2026-11-30: Gemini, ChatGPT y Perplexity adoptaron sin rechazar ningún componente, en la auditoría IA vs IA ordenada por Sergio)

Las instrucciones documentan obligaciones; los mecanismos las hacen cumplir. Jarvis ejecuta y propone; no autocertifica ni autoriza su propia entrega en operaciones controladas. Una falla repetida se cierra con un mecanismo o con el ajuste de uno existente — nunca con otra skill de texto ni con una disculpa.

## La arquitectura (5 componentes)

1. **Registro de contratos:** índice mínimo generado por script desde las cabeceras de las skills (operación → skill, hash, verificador); ningún campo lo escribe Jarvis a mano. Fase 1: solo las operaciones críticas activas — reportes, bloqueos, publicación, arbitraje.
2. **Compuertas por herramienta:** el disparador es la herramienta invocada, no un clasificador. Las precondiciones viven en la herramienta: el emisor de reportes impone la plantilla de `data_presentation`; el cierre de bloqueos exige las alternativas y la evidencia del board que manda `resolucion_auditada_de_bloqueos`. Ningún texto de tarea o de cron anula una compuerta.
3. **Cola de salida con tres estados:** PASS / FAIL / UNKNOWN — UNKNOWN bloquea. La autorización es fresca, la calcula el verificador al verificar y va ligada al hash del artefacto, la operación y la versión del contrato: si el artefacto cambia, la autorización caduca. Un reintento; luego UNKNOWN.
4. **Monitor de evidencia y guardián:** la evidencia válida es el registro del runtime (que Jarvis no edita), los hashes calculados por el verificador y los estados externos (Buffer, web servida, respuestas del board en sus plataformas). El guardián es detección, no compuerta; su latido vive en un estado externo y una prueba semanal con un artefacto sembrado confirma que atrapa.
5. **Auditor independiente selectivo:** solo donde un script no decide; el paquete lo arma un script desde disco y el registro, nunca el resumen de Jarvis; por unidad de trabajo, con caché por hash (prioridad de tokens).

## Alcance honesto por superficie (hechos verificados de la máquina, 2026-11-30)

- **Bloqueo real:** publicación, distribución, cierre de bloqueos y entregas por canal controlado — hasta donde lo sostienen la verificación y el estado externo. En esta VM no hay aislamiento criptográfico de Jarvis (acceso amplio a su propia máquina): el control es autorización fresca + entrega controlada + contraste externo + detección de evasiones, y se declara así, sin prometer aislamiento total.
- **Solo detección:** chat directo y voz en texto libre — no existe gancho síncrono que intercepte la salida. Los reportes formales que Sergio lee en el chat cuentan como plantilla obligatoria + detección, no como bloqueo. La voz no entrega reportes ni cierres formales.

## Piloto y promoción

- Orden de construcción: registro → emisor de reportes → cierre de bloqueos → pruebas de regresión con los artefactos históricos (F5 y su recurrencia; la recurrencia de cierres sin board) incluidas pruebas de evasión → cola de salida → monitor y guardián → auditor selectivo.
- Ningún control se declara protegido sin prueba ciega o de evasión por superficie. Se reporta el porcentaje de entregas reales que pasan por el mecanismo: el éxito no es «scripts funcionando», es defectos interceptados dentro de la cobertura y evasiones detectadas fuera de ella.
- Métrica de las dos primeras semanas: 0 correcciones de Sergio en categorías con compuerta · tokens +≤10 % · el guardián atrapa el artefacto sembrado cada semana · el catálogo de skills no crece sin un control asociado.

## No repetir (lista del board, adoptada)

Checklists autoaplicados · campos de evidencia que Jarvis escribe · una skill por falla · compuertas de texto como control · dar una falla por resuelta porque los jueces aprobaron la redacción · cerrar una falla con disculpa · prometer bloqueo en chat o voz sin gancho comprobado.

## Límites

- No reemplaza a `arbitro_universal` (piezas), a `resolucion_auditada_de_bloqueos` (el procedimiento que la compuerta de cierre hace cumplir) ni a `auditoria_cruzada_entre_ias` (la metodología que produjo esta arquitectura).
- Esta skill no puede interceptar el texto libre de chat y voz: esa superficie queda en detección mientras la plataforma no ofrezca un gancho síncrono.
