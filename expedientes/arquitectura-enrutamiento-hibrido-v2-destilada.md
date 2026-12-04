# Arquitectura de enrutamiento híbrido de la casa — v2 DESTILADA

**Fecha:** 2026-12-03 · **Origen:** v1 del mismo día, revisada por dos agentes independientes (crítico de arquitectura: SÓLIDA CON RECORTES · auditor de reglas de la casa: COMPATIBLE CON AJUSTES) y destilada por el integrador. Esta versión reemplaza a la v1 como documento de trabajo.
**Naturaleza (una sola declaración):** un mapa que ordena lo que ya existe. No reemplaza ninguna skill ni duplica sus datos: apunta a ellas.

---

## 1. La puerta es un conjunto de reglas y validadores, no un agente en serie

- La «puerta única» son las reglas de ruteo del gestor ejecutadas por validadores deterministas (`arbitro.py`, `enjambre.py`, `vigia.py`) y por Jarvis **solo en los encargos que él despacha**.
- Los crons nacen autónomos, como hoy: manifiesto desde la plantilla, validado por script, vigilados por `vigia.py`. Ningún trabajo programado espera a un agente para nacer.
- **Exención trivial:** petición de un paso y cierre inmediato → ejecución directa, sin puerta ni verificaciones (el mismo criterio de exención del Enjambre y del árbitro de proceso). La compuerta completa es para lo no trivial.

## 2. Un solo procedimiento de ruteo: el del gestor

No hay dos secuencias. El procedimiento único es el de 5 pasos de `gestor_ias_conectores`; las seis verificaciones de la lámina HPE son la **lectura visual** de ese mismo procedimiento, no un segundo procedimiento:

| Lámina (visual) | Procedimiento del gestor (operativo) |
|---|---|
| Clasificación | Paso 1 — clasifica la tarea y carga su skill rectora |
| Capacidad · Salud · **Datos** | Paso 2 — elegibilidad: modalidad, contexto, salud del proveedor **y saneamiento de datos** (norma 16: salud, finanzas, estatus migratorio, credenciales nunca salen; todo tier gratuito es superficie pública a efectos de datos). Incluye la condición SOLO TEXTO de todo plan gratuito, con la excepción Gemini-web |
| Puntaje | Paso 3 — primario por la matriz: **la función asignada manda**; el puntaje desempata entre elegibles, nunca rutea solo ni sustituye a la elegibilidad |
| Calidad | Transversal: el listón lo fija la skill rectora (árbitro de otra familia si el producto sale; manifiesto de vigilancia si es multipaso; cifras del anexo determinista) |
| Presupuesto | Paso 4 — contingencias vivas (planes B y C) + **un solo presupuesto por corrida**; si la tarea se parte, esa declaración ES el presupuesto del manifiesto del Enjambre, no una segunda |
| (cierre) | Paso 5 — registro de la llamada: ruta, modelo, skill rectora, resultado y, cuando el proveedor lo da, tokens reales — la corrida cierra comparando **gasto real vs presupuesto**; lo que no se puede medir se declara «sin medir», no se estima |

## 3. El flujo destilado (7 pasos)

1. **Petición** — Sergio, un frente o un cron (estos últimos, autónomos por la §1).
2. **¿Trivial?** — un paso y cierre inmediato → ejecución directa. Fin.
3. **¿Mecánica?** — si un script puede hacerla, la capa de scripts la absorbe ANTES de asignar asiento: `distribuir.py`, `sync_repo_board.py`, conteos, hashes, diffs. Ningún token de IA paga trabajo mecánico.
4. **Ruteo** — el procedimiento de 5 pasos de la §2, con la ruta declarada (primario + contingencias + presupuesto) y la cuota **reservada** contra el contador del asiento al declararla (la cuota es compartida entre corridas: dos corridas no presupuestan dos veces contra el mismo cupo).
5. **¿Se parte?** — si admite unidades independientes → **Enjambre** (patrón de ejecución, no un nivel: consume los mismos asientos, con manifiesto validado y un solo integrador). Si no → ejecución directa por el recurso asignado, con el paquete completo en un solo envío.
6. **Ejecución vigilada** — árbitro de proceso si es multipaso; vigía si es Enjambre; freno compartido ante 429/CAPTCHA: se releva, jamás se fuerza.
7. **Respuesta y cierre** — resultado verificado contra su listón; reconciliación de costo (real vs presupuesto); relevo o fallo asentados en la matriz en el mismo acto. La mejora descubierta se asienta en su skill dueña — como regla lateral permanente, no como paso del flujo.

## 4. Los niveles son bandas, no pools

- **Definición única:** N1 ≥ 8,0 · N2 6,0–7,9 · N3 < 6,0, sobre el puntaje quincenal (Inteligencia 30 % · Cuota 25 % · Confiabilidad 25 % · Conexión 10 % · Tope 10 %).
- **Los puntajes, las cuotas y la salud viven SOLO en la matriz del gestor.** Esta arquitectura no republica ninguna cifra: la copia nace desactualizada (la v1 lo demostró en su primer día: NVIDIA figuraba como ruta verificada sin estarlo, y Grok como banca activa estando bloqueado por su límite).
- **La unidad de ruteo es la función** (las cadenas v4 y la función asignada en la matriz), no el nivel: los asientos no son intercambiables — cada uno tiene sesión, persistencia y modalidad propias.
- **Frontera $0:** solo rutas gratuitas **verificadas con fecha** en la matriz. Una ruta sin verificación en vivo no es una ruta: no entra a la tabla hasta re-verificarse. Si pide pago, se declara caída y se releva.
- Cada asiento aparece **una sola vez**, en su nivel; su canal (API, repo o web) es un atributo del asiento, no otro recurso.

## 5. Fallo total — la regla que faltaba

Si TODOS los recursos elegibles para una función están caídos o sin cuota:

1. El relevo entre niveles respeta siempre el **nivel mínimo** que fijó la clasificación y la **independencia de familia** del árbitro: un fallback ciego que viole cualquiera de las dos no es un relevo válido.
2. Si ningún relevo válido existe: la petición queda **diferida con estado declarado** — causa, y hora de reintento atada a la liberación más próxima conocida del proveedor (nunca una espera sin reloj).
3. Lo urgente no espera en silencio: se reporta a Sergio como **estado** (qué se difirió, por qué, cuándo se reintenta) en el mismo acto — no como pedido de aprobación, salvo los casos cerrados de `protocolo_resolucion_contingencia`.

## 6. Límites

- La arquitectura ordena la cuota; no la crea. Los topes son los de cada proveedor, verificados en la matriz.
- No sustituye las compuertas de las skills rectoras: las encadena en un solo flujo visible.
