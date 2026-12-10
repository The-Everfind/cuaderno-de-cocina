# DEROGADA — vigilancia_de_silencio (2026-12-07)

**DEROGADA el 2026-12-07 — fusionada en `guardian_sistema` (tarea 230, Flujo Delta v1.0.0). NO INVOCAR.** Esta copia del repositorio queda solo como registro histórico; el texto original se conserva intacto debajo.

---

# Vigilancia de silencio — detectar lo que no ocurrió

Define y mantiene los trabajos que detectan la AUSENCIA: trabajos programados deshabilitados en silencio, publicación ausente a su hora, sesiones delegadas sin avance, escalones de relevo caídos — con mensaje diario de «todo en orden» cuando no hay novedad — p. ej. «¿por qué amaneció sin publicar?» o «revisa que ningún guardián quedó apagado tras el incidente». Corre por cron o gancho, nunca por decisión de Jarvis en el turno. NO usar para reaccionar a un fallo dentro de una corrida (rige `provider_quota_contingency_ladder`), ni para propagar reglas a los cuerpos de los trabajos (rige `scheduled_job_rule_sync`), ni para juzgar piezas (rige `arbitro_universal`): esta skill vigila lo que no pasó; no repara ni juzga.

## La regla (orden de Sergio, 2026-11-29: «publica en los horarios establecidos sin fallar»)

Lo que no ocurrió no produce salida que lo delate: cada ausencia esperada tiene un vigilante programado que la contrasta contra el estado real y la reporta el mismo día. Un trabajo de producción o un guardián deshabilitado en silencio se reporta como titular el mismo día, nunca se descubre al día siguiente. (Diseño: arbitraje del board sobre la compuerta v2, adoptado por Sergio el 2026-11-29; procedencia según el ajuste 17.)

## Qué se vigila (las ausencias)

1. **Trabajos deshabilitados o sin corrida**: todo trabajo programado de producción y todo guardián figura habilitado y con su corrida en la ventana esperada; el que no, es hallazgo.
2. **Publicación ausente a su hora**: cada slot del esquema vigente tiene su pieza publicada y verificada en lo servido; el slot vacío a su hora + margen es hallazgo, no se espera al cierre del día.
3. **Sesiones delegadas sin avance**: toda sesión de navegador o subagente con un temporizador; vencido el plazo sin entrega ni escalación, es hallazgo.
4. **Escalones de relevo caídos (chequeo previo)**: antes de cada ventana de producción, cada escalón de las escaleras de jueces y de foto se prueba con una llamada real; el escalón caído se reporta antes de la ventana, no durante.
5. **Los vigilantes mismos**: un guardián que no corrió es la ausencia de mayor prioridad — esta skill vigila a los vigilantes.

## Pasos

1. **Inventario de expectativas**: qué debió ocurrir, a qué hora y con qué evidencia comprobable (permalink, resultado de corrida, respuesta del escalón). Sin expectativa escrita no hay silencio detectable.
2. **Contraste por herramienta** contra el estado real en la ventana fijada: estado y corridas de los trabajos, lo servido, el registro de sesiones. Nunca por recuerdo.
3. **Sin novedad**: mensaje diario de «todo en orden» con la lista de expectativas contrastadas — el silencio del vigilante también sería una ausencia.
4. **Con hallazgo**: alerta como titular el mismo día, con la causa y el paso de resolución en curso; la reparación corre por `resolucion_auditada_de_bloqueos` y la escalera vigente, no por esta skill.
5. **Cierre de incidente**: tras cualquier incidente de proveedor o de ejecución, esta vigilancia verifica que cazas Y guardianes queden habilitados antes de dar el incidente por cerrado (salvaguarda permanente de Sergio, 2026-11-29).

## Estado del mecanismo

Norma vigente desde el 2026-11-29. Los mecanismos concretos — guardián independiente de crons, temporizador de sesiones delegadas, chequeo previo automatizado de escalones — son **SOLO DISEÑO** hasta la fase 3 de construcción: hoy la detección corre por los guardianes de publicación existentes y la supervisión posterior de `compuerta_de_skills`, y ninguna cobertura se declara operativa sin su trabajo corriendo y verificado.

## Precedentes

- **Falla 11 (2026-11-29)**: 9 trabajos de producción y 3 guardianes quedaron deshabilitados en silencio tras el incidente del día anterior; la mañana amaneció vacía y solo se detectó cuando Sergio preguntó.
- **Falla 10 (2026-10-19)**: sesión de LinkedIn trabada 3,5 h sin publicar ni escalar; Sergio lo descubrió.

## Límites

- No repara ni releva: detecta y reporta; la solución corre por las skills del frente afectado.
- No crea crons ni ganchos por sí misma en esta fase: define qué deben vigilar; su construcción es la fase 3.
- No sustituye a los guardianes de publicación de cada frente: los vigila a ellos además de a la producción.
- Su solapamiento con `scheduled_job_rule_sync` es nulo por diseño: aquella escribe reglas en los cuerpos; esta detecta que lo programado no ocurrió.
