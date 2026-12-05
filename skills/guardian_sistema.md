---
name: guardian_sistema
description: Guardián permanente del sistema de Jarvis — script guardian.py (stdlib pura) con cinco roles (revisor, auditor, vigilante, director, ejecutor), modo estándar de enjambre de boards internos por frentes y modo flujo que ejecuta los ajustes mecánicos conforme salen resultados sellados, en enjambre y con ledger idempotente. Usar para auditar la deriva del sistema contra su foto congelada, detectar duplicados byte a byte, preparar el manifiesto de boards por frente y procesar unidades de ajuste verificadas. NO usar para juzgar contenido normativo ni para aplicar cambios fuera de la lista blanca mecánica.
---

# Guardián del sistema — cinco roles, un script

Sistema: `~/workspace/guardian-sistema/guardian.py` + `config.json`. Creado por orden de Sergio (2026-12-04); Jarvis lo audita antes de darlo por vigente.

## Cuándo corre

- **Por reloj:** un cron diario lo lanza en modo completo; cada pasada deja latido en `estado.json` y, si la ventana de 26 h venció, la pasada siguiente lo declara en su reporte (nada de silencios). El script no se instala solo en cron: el job lo crea quien opere el sistema.
- **A mano:** `python3 guardian.py --solo-revisar` (sin ejecutor), `--autoprueba` (19 pruebas internas), `--flujo unidades.json` (procesa unidades de ajuste sueltas), o pasada completa sin flags.
- **Reporte:** `reporte-ultimo.md` + código de salida (0 limpio · 2 hallazgos que exigen acción · 3 deriva en gobierno o ventana vencida · 1 error).

## Los cinco roles

1. **Revisor** — recomputa los sha256 de las 122 SKILL.md y los 8 archivos de gobierno contra la foto de la corrida `revision-sistema` y reporta cambiado / nuevo / desaparecido.
2. **Auditor** — duplicados byte a byte por hash sobre el universo de scripts propios (definición mecánica del encargo auditado), conteos reproducibles contra el inventario congelado, y una **heurística declarada** de líneas normativas repetidas literalmente en 2+ archivos vivos (candidatas a regla sin fuente canónica; no prueba redundancia semántica).
3. **Vigilante** — latido con marca de tiempo por pasada; ventana vencida = hallazgo declarado, nunca silencio.
4. **Director** — cierra cada pasada con el siguiente paso obligatorio escrito en el reporte y el código de salida.
5. **Ejecutor** — borra SOLO copias redundantes byte a byte dentro de la lista blanca de `config.json` (directorios de respaldo/versiones), con respaldo previo verificado por hash. Jamás toca archivos únicos o vivos, SKILL.md, gobierno ni `custom-skills/`. Lo normativo lo reporta y no lo toca.

## Modo estándar: enjambre de boards internos

En cada auditoría periódica el objeto se parte en **5 frentes con dueño exclusivo** (skills propias · skills del sistema · scripts y sistemas · gobierno y memoria · flujos y disco; partición en `config.json`). El guardián genera el manifiesto por frente —frente, objeto exclusivo, vara (el encargo auditado), destino— y **valida que ningún archivo pertenezca a dos frentes**; con colisión, el manifiesto es inválido y no se despacha nada. Por cada frente se lanza su propio board interno en paralelo y un solo integrador une los productos sellados y emite el veredicto consolidado.

## Modo flujo: ajustes en enjambre, conforme salen resultados

Orden de Sergio (2026-12-04): «conforme salen resultados se van ejecutando los ajustes, en enjambre también», organizado para que no se pisen los datos ni las ejecuciones. Cada resultado verificado y sellado (de un board, de una destilación, de una pasada) genera una **unidad de ajuste** en `unidades-pendientes.json` (o en un archivo suelto para `--flujo`): `id` de cambio, **archivos propios exclusivos**, tipo (`mecanico` de lista blanca / `normativo`) y **hash esperado del estado previo** de cada archivo. La pasada normal consume las pendientes; `--flujo <archivo>` las procesa al momento.

La cadena es mecánica y siempre en este orden: **resultado sellado → unidad creada → validación de exclusividad → ejecución con respaldo → verificación por hash → asiento en el ledger** (`ledger-ejecuciones.json`: id, archivos, hash antes/después, estado, marca de tiempo).

- **Anti-colisión:** antes de despachar se valida que ningún archivo pertenezca a dos unidades activas; si dos unidades reclaman el mismo archivo, se rechazan ambas y repartir de nuevo es del integrador. Un solo escritor por archivo: lo compartido lo toca solo el integrador; cada unidad escribe únicamente dentro de su manifiesto.
- **Idempotencia:** los ids son de un solo uso. Reejecutar una unidad ya asentada es un **no-op declarado**, nunca una doble aplicación; un reintento exige un id nuevo.
- **Compuerta de hash previo:** si el archivo ya no coincide con el hash que vio el resultado sellado (cambió entretanto), la unidad se **detiene** y se reporta — jamás se fuerza.
- **Operaciones mecánicas:** `borrar` y `sustituir`, solo dentro de la misma lista blanca del ejecutor, con respaldo previo verificado por hash en `respaldos/flujo/`.
- **Lo normativo no se ejecuta:** la unidad queda asentada en el ledger como «reportada», a la espera de la decisión que corresponda.

## Límites honestos (lo que NO hace)

- **No juzga:** el guardián prepara y despacha manifiestos y aplica la vara mecánica; el juicio semántico (redundancia real, contradicción, qué versión manda) lo hacen los boards lanzados y, en última instancia, Sergio. La heurística de líneas repetidas es candidata, no veredicto.
- **No lanza los boards por sí mismo:** genera y valida el manifiesto (`manifiesto-enjambre-ultimo.json`); despachar agentes es de Jarvis.
- **No corrige normas:** todo cambio normativo queda reportado (en el modo flujo, asentado como «reportado» en el ledger); el ejecutor y las unidades mecánicas solo conocen la lista blanca.
- **No crea las unidades:** las unidades de ajuste las genera quien sella el resultado (Jarvis o el integrador de un board) a partir de un hallazgo verificado; el guardián las valida, las ejecuta si son mecánicas y las asienta — no inventa ajustes ni decide qué resultado merece unidad.
- **La foto manda:** si la foto (`objeto-*-sha256.txt`) envejece, el revisor reporta deriva legítima como deriva; refrescar la foto es un acto aparte, con su corrida.
