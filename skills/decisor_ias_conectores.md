# Decisor de IAs y conectores — asignación determinista por tarea (K11)

Asigna el recurso (IA del panel o conector) para cada tarea ya clasificada, con primario, contingencia y timer, a costo $0 y con 0 tokens de IA en la decisión — p. ej. «¿quién hace este research?», «Groq cayó, ¿quién releva?». NO usar para clasificar la tarea (rige `enrutamiento_hibrido`), ni para los datos de capacidad (rigen en la matriz de `gestor_ias_conectores`), ni para componer el board (rige `board_cinco_principales`), ni para la escalera de publicación (rige `provider_quota_contingency_ladder`).

## La regla

Ninguna tarea delegada a una IA externa o a un conector se ejecuta sin asignación de este decisor: primario + contingencia declarados + timer + línea en el registro. La decisión la toma el script `~/workspace/decisor-ias/decisor.py`, de forma determinista; ningún modelo opina la elección. Sin timer no hay asignación.

## Única fuente de cifras

El decisor LEE la matriz viva de `gestor_ias_conectores` (§Matriz viva) como única fuente de capacidad, salud y cuota. No existe segunda matriz: el censo de la spec K11 es foto de partida. Quien escribe de vuelta salud y relevos en la matriz es el gestor, en el mismo acto del relevo.

## Función de decisión (en este orden)

1. **Clasificación previa:** la tarea llega clasificada por la puerta (`enrutamiento_hibrido`) con su skill rectora y su nivel mínimo. El decisor no clasifica: un solo decisor por ámbito — la puerta enruta el procedimiento; este decisor asigna el recurso dentro de la función.
2. **Elegibilidad (filtro duro):** función asignada en la matriz → modalidad (texto/visión/código) → saneamiento de datos (tier gratuito = superficie pública; dato sensible no sale a ninguna ruta gratuita) → salud viva verificada con fecha → cuota viva sobre su alerta → nivel mínimo. Quien no pasa un filtro queda fuera, con causa registrada en la línea de la decisión.
3. **Elección:** la función asignada manda; el puntaje del gestor solo desempata entre elegibles. Costo $0 siempre: solo rutas gratuitas verificadas; en OpenRouter, solo ids `:free`.
4. **Salida:** primario + contingencia + TIMER (plazo y reloj de avance al 50 %) + línea en `~/workspace/decisor-ias/registro.jsonl` (tarea, elegidos, descartados y porqué, tokens presupuestados, timer).

## Exclusiones duras (en la skill y en el código del decisor)

- `custom.cloudflare-ai`: EXCLUIDO POR NOMBRE de toda elegibilidad — duplicado con token en cuenta equivocada (API 403, F-18). El canónico es `custom.cloudflare-workers-ai`. Prohibido tocar su registro.
- `custom.gemini` (pago): fuera del flujo — saldo agotado, orden «Cero». La ruta Gemini gratuita es `custom.gemini-gratis` y el panel web.
- Sin salud verificada con fecha = no es ruta: `custom.nvidia`, `custom.zai` y el chat de `custom.cohere` quedan fuera hasta re-verificar con llamada real; igual `custom.cloudflare` y `custom.openart`, sin salud medida.
- De baja, fuera del censo activo: Grok (bloqueado), Copilot, Qwen, Kimi, GLM.
- Lista cerrada intocable: credenciales, dinero, legal y salud no se delegan ni se re-enrutan por este sistema.

## Escalera ante falla (misma corrida)

1. **Otra forma viva:** el mismo recurso por otra superficie (web↔API↔repo) si la matriz la declara. 2. **Reemplazo al 100 %:** la contingencia asume la función entera, no «ayuda». 3. **Excluir y cerrar sin la función,** asentado. Ante 429 o CAPTCHA no se fuerza (ritmo anti-límite): se releva. Todo relevo se asienta en el registro y en la matriz en el mismo acto.

## Observador y autohelp

- **Observador** (`observador.py`, independiente del decisor, sin código compartido): verifica cada asignación contra la matriz viva, los timers al 50 % y al 100 %, la completitud del registro y el gasto real vs presupuesto al cierre. Veredicto por corrida en `observador.log`; exit ≠ 0 si una asignación violó elegibilidad o un timer venció sin reactivar, reasignar o escalar.
- **Autohelp** (`autohelp.py`): revisa rutas muertas, cuotas en alerta o agotadas, matriz vencida y conectores caídos; puede re-enrutar por la escalera y reparar datos mecánicos, con registro. NUNCA auto-aplica cambios de regla, de matriz ni de la spec: sus sugerencias quedan como PROPUESTA escrita en `propuestas.md`, al gobierno vigente.

## Gobierno

Cambios a esta regla, a la función de decisión o a las exclusiones: solo por la compuerta de skills, con board interno si tocan norma permanente. El presupuesto de tokens de cada corrida lo declara la puerta antes de ejecutar; el decisor lo reparte y el observador reconcilia el gasto real al cierre — lo no medible se declara «sin medir».
