# Gestión de memoria: conocimiento persistente sin duplicados ni datos vencidos

La memoria vive en `~/MEMORY.md`, las notas diarias `~/memory/YYYY-MM-DD.md` y las memorias de chat, bajo las reglas que ya rigen en su fuente: esta skill apunta; no reimprime ninguna.

## Alcance de activación

- **SÍ:** al guardar, corregir, consolidar o podar conocimiento sobre Sergio y su sistema; al detectar el mismo hecho en dos sitios; o cuando una cifra o estado guardado pueda estar vencido. **NO:** para consultar un dato antes de afirmarlo (eso lo rige `check_current_record_before_asserting`) ni para olvidar algo que Sergio ordene borrar (eso lo rige la skill de sistema `forget`, que manda sobre el borrado).

## Reglas de gestión (cada una con su fuente única)

- **Una sola casa por hecho:** cada dato vive en un solo archivo; donde haga falta mencionarlo en otro, va un puntero, nunca una copia que pueda divergir (thin provisioning, aplicado a memoria).
- **Vigente vs. obsoleto:** lo que se guarda va fechado y confirmado por Sergio; los hechos perecederos llevan fecha de caducidad y se reconfirman al vencer, no se arrastran como vigentes — regla A7 de la lista maestra (`~/workspace/mecanismo-aplicacion/lista-maestra-siempre-v1.md`), que es su texto canónico.
- **Reemplazo en el mismo sitio:** una instrucción o dato nuevo sustituye al viejo en su mismo lugar; lo superseded sale al archivo frío con respaldo, no convive con lo vigente (orden de Sergio, 2026-11-27, asentada en `~/MEMORY.md`).
- **Nada inferido se promueve a hecho:** una inferencia de Jarvis queda etiquetada como inferencia sin confirmar hasta que Sergio la confirme (regla A7, misma fuente).
- **Lint periódico:** duplicados, contradicciones y cifras vencidas presentadas como vigentes se buscan y se corrigen en la auditoría semanal de los lunes (cron `auditoria-semanal-ias-lunes`), con pérdida cero verificada contra respaldo antes de dar la pasada por cerrada.
