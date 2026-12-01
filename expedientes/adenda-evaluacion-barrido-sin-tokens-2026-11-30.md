# Adenda — Evaluación del «barrido sin tokens»: el objeto es su funcionamiento

**Fecha:** 2026-11-30 · **Origen:** precisión de Sergio en la misma llamada.
**Relación:** adenda de `expedientes/consulta-programa-sync-sin-ia-2026-11-30.md`. Si algo de esta adenda contradice el expediente original, manda esta adenda.

## Precisión del encargo (orden de Sergio)

- El sistema se llama **el barrido sin tokens**. Así se le nombra desde ahora.
- Lo que el board evalúa NO es el código línea por línea. El código va en los anexos solo como referencia de apoyo.
- Lo que se evalúa es **cómo funciona**: qué lo gatilla, la dinámica de su funcionamiento y cómo ingresa en el flujo del board — si está bien dentro del flujo y si funciona.
- Sergio agrega un criterio nuevo, que es parte de esta evaluación: **el costo en recursos del anfitrión** (ver punto 4).

## Cómo funciona

**Qué lo gatilla.** Un temporizador del sistema operativo de la máquina virtual (systemd timer) cada 5 minutos. No lo gatilla ninguna IA, ningún mensaje y ningún evento de los chats. Es un reloj del sistema, no una decisión de un agente.

**La dinámica, corrida por corrida.**
1. El temporizador despierta el programa y este toma un candado: si otra corrida estuviera en curso, sale sin hacer nada.
2. Revisa EN LOCAL la carpeta de la cola y si la copia pública del gestor cambió. Esta revisión no llama a GitHub.
3. Si no hay lote: escribe su archivo de estado y el proceso TERMINA. Medido en su primera corrida por temporizador: 72 milisegundos de procesador, salida exitosa. Entre corridas el programa no existe como proceso: no ocupa memoria residente.
4. Si hay lote: escaneo determinista de saneado por archivo (el que falla queda en la cola y levanta la bandera de excepción); subida por la CLI de GitHub con SHA previo; verificación por lectura de vuelta; borrado de la cola solo de lo verificado; parada inmediata ante señal de límite de tasa, sin reintentos.
5. Al cierre escribe su estado en `hidden_files/sync-program-state.json` y, SOLO si subió algo o hubo excepción, una nota breve en el registro diario.
6. La bandera de excepción es una SALIDA, no un gatillo: es lo único que puede despertar después a un agente, que juzga solo ese caso.

**Cómo ingresa en el flujo del board.** Sustituye un solo tramo: el traslado mecánico «cola local → repositorio», que antes hacía el cron de agente. Todo lo demás queda igual: los frentes depositan expedientes y respuestas en la misma cola, el board lee del repositorio como siempre, Jarvis lleva los casos y trae los veredictos. Cambia quién mueve el tramo y a qué costo: cero tokens, porque ningún modelo participa. El cron de agente (hoy cada 4 h) queda como red de respaldo hasta que esta evaluación se cierre y se decida su apagado.

## Qué evaluar (reemplaza a la lista del expediente original)

1. **El gatillo.** ¿Reloj fijo cada 5 minutos o disparador por evento cuando cae un archivo en la cola? Ventajas, riesgos y costo de cada uno.
2. **La dinámica.** ¿El ciclo despertar–revisar–morir es el diseño correcto para este tramo? ¿Qué pasa cuando la máquina virtual se reemplaza (el temporizador vive fuera de la carpeta personal y se pierde; el instalador queda en el workspace)? ¿Alcanza con eso y con el cron de respaldo?
3. **El ingreso en el flujo.** ¿Encaja con cómo los frentes encolan y con los tiempos que el board espera? ¿Rompe algo del circuito vigente: frescura de respuestas, orden de los expedientes, la compuerta de saneado como único filtro antes de publicar?
4. **El costo en recursos del anfitrión (criterio de Sergio).** Estos programas corren en el mismo entorno que Jarvis: procesador y memoria compartidos y pequeños (la VM declara 1,5 procesadores compartidos y unos 6 GB de memoria). Un programa residente o muy frecuente podría volver lento al propio Jarvis. Datos de este caso: el barrido sin tokens NO es residente, usa 72 milisegundos de procesador por corrida y cero memoria entre corridas. Pregunta al board: ¿debe fijarse una regla de la casa para programas así — huella máxima, frecuencia máxima, prohibición de residentes sin aprobación — antes de que se acumulen?
5. **Veredicto por miembro:** apruebo / apruebo con cambios / rechazo, con razones, sobre el funcionamiento dentro del flujo (no sobre el código).
