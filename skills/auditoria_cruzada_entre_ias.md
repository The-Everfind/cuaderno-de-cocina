# Auditoría cruzada entre IAs — metodología de trabajo IA vs IA

Metodología del board para resolver problemas del sistema (una falla recurrente, un diseño, una decisión de arquitectura): el problema se presenta con contexto y data completos, cada IA diagnostica y propone en independiente, las propuestas se cruzan para crítica mutua, el agente aludido complementa con sus respuestas verificadas sobre su propia máquina, y el board converge a una solución única que se implementa y se asienta — p. ej. «preséntalo al board IA vs IA para llegar a una solución». NO usar para juzgar una pieza (rige `arbitro_universal`) ni para distribuir skills ya cerradas (rige `propagacion_actualizaciones_skills`).

## La regla (orden de Sergio, 2026-11-30: «complementa sus hipótesis con tus respuestas y cruza la información entre IAs; haz un skill con esta metodología de trabajo entre IAs»)

Ningún problema del sistema se resuelve con la opinión de una sola IA ni con la del propio agente afectado: corre el ciclo completo de rondas con el board, en chats dedicados, y la convergencia se implementa y se asienta. Sergio queda fuera del flujo: interviene solo si el board entero no puede resolverlo (regla de escalada de `resolucion_auditada_de_bloqueos`).

## El ciclo — paquete y 3 rondas

0. **El paquete** (lo arma Jarvis; rige `contexto_completo_al_juez`): problema en una frase · la data con evidencia, sin filtro del interesado (registro de fallas, fechas, cifras) · lo ya intentado y por qué no alcanzó · cómo funcionan los sistemas y flujos afectados, la máquina real · las hipótesis del propio Jarvis, marcadas como hipótesis · restricciones (costo $0, superficies, tokens). Sin paquete completo, la auditoría no corre.
1. **Ronda 1 — independiente:** cada IA del board recibe el paquete en su chat dedicado (uno por IA, creado para esa auditoría) y responde sin ver a las demás: diagnóstico con causas ordenadas y evidencia · por qué falló cada intento previo · propuesta con mecanismo concreto (disparador, ejecutor, cómo bloquea antes de la entrega, cómo se verifica, qué pasa si el mecanismo falla) · métrica a dos semanas · autoataque a su propia propuesta. «Más disciplina» no cuenta como mecanismo.
2. **Ronda 2 — crítica cruzada:** Jarvis cruza las propuestas: cada IA recibe las de las demás en resumen fiel y las critica contra la data y la máquina real, responde las preguntas abiertas del board y propone la solución convergente. Las concesiones se registran: una IA que corrige su propuesta suma, no resta.
3. **Ronda 3 — complemento del aludido:** Jarvis responde con hechos verificables de su propia máquina las preguntas que el board dejó abiertas (capacidades reales, permisos, registros que no puede editar) y cruza esas respuestas a todas las IAs; cada una confirma: adoptar / adoptar con cambios (cuáles) / rechazar (por qué). Si hay desacuerdo, cierra Claude como árbitro final de diseño.
4. **Cierre y asiento:** la solución convergente se implementa en el orden que el board fijó, se prueba contra los artefactos reales que originaron el problema (incluidas pruebas de evasión donde apliquen) y la norma resultante se asienta en la skill dueña — una sola; no nace una skill nueva por problema salvo que la metodología misma cambie. El resultado se reporta a Sergio con la cobertura honesta por superficie: qué quedó bloqueado, qué solo detectado, qué no protegido.
5. **Destilación iterativa (corrección de Sergio, 2026-11-30):** las hipótesis y la solución no son de Sergio ni de Jarvis — son del cruce. Cerrada una convergencia, su resultado se alimenta con DATA NUEVA (piloto construido y verificado, respuestas a las preguntas abiertas, artefactos reales) y vuelve a entrar al board en los mismos chats dedicados, pidiendo a cada IA: qué se confirma con la data, qué se corrige y qué pregunta nueva abre. Se repite hasta que una ronda no produzca cambios materiales; esa ronda sin cambios es el cierre del ciclo. Cada ronda guarda su síntesis en el registro del frente, con las correcciones materiales marcadas — una ronda con correcciones nunca se reporta como cierre.

## Reglas de operación

- Chats dedicados por IA y por auditoría: no se mezcla con distribuciones ni con arbitrajes de piezas.
- Todo en paralelo: cada ronda se lanza a todas las IAs disponibles a la vez; una IA topada por su límite entra cuando se levante, sin detener a las demás (ritmo anti-límite: no forzar).
- Texto plano pegado en planes gratuitos (regla de solo texto de `gestor_ias_conectores`); a Perplexity el paquete va autocontenido en cada auditoría, porque no persiste entre conversaciones.
- **COMPUERTA DE PAQUETES (2026-12-04, estándar firmado del board de prompts):** todo encargo a otra IA desde esta skill pasa antes por ~/workspace/contexto-completo-prompts/validar_paquete.py; sin paquete válido, no hay despacho. El estándar íntegro vive SOLO en su sede única, la skill contexto_completo_prompts: esta línea es puntero y regla breve, no el texto. **DUPLICACIÓN_AUTORIZADA_MOTIVADA (L-10, 2026-12-04): autorizada solo para esta cita corta; el bloque completo vive únicamente en su sede, la skill `contexto_completo_prompts`.**
- Los resúmenes que Jarvis cruza son fieles: incluyen los autoataques y las concesiones, y no omiten lo que incomoda al propio Jarvis — el problema presentado suele ser suyo.
- Ninguna ronda se declara cerrada sin la respuesta íntegra de la IA en la mano: un «enviado» no es un dictamen.

## Precedente

- **Auditoría del no uso recurrente de skills (2026-11-30, fundacional):** 3 IAs en ronda 1 independiente convergieron sin verse en la causa raíz (sin separación ejecutor/autorizador no hay solución); la ronda 2 produjo una arquitectura fusionada única; el complemento de Jarvis fijó el alcance real de su máquina (sin gancho síncrono de salida; control = verificación + estado externo + detección).
- **Destilación JCES ronda 1 (2026-11-30):** con el piloto 12/12 como data nueva, el board confirmó la arquitectura y produjo correcciones materiales — separar STRUCTURAL_PASS de EVIDENCE_VERIFIED (ChatGPT), el 12/12 autocertificado exige hash externo y reejecución por tercero (Perplexity), y la pregunta convergente de veracidad/procedencia a costo $0 (las tres). Síntesis: `~/workspace/mecanismo-aplicacion/jces/destilacion-sintesis-2026-11-30.md`. Como hubo cambios materiales, el ciclo continúa a ronda 2.

## Límites

- No sustituye al arbitraje de piezas (`arbitro_universal`) ni a la distribución (`propagacion_actualizaciones_skills`): esta metodología resuelve problemas del sistema y decisiones de arquitectura.
- La convergencia del board no se implementa si contradice una orden vigente de Sergio: se le presenta con las soluciones evaluadas y se espera su decisión.
- Costo $0: una IA que exija pago para participar entra cuando su plan gratuito lo permita o se la releva por otra del board.

## Sala de debate (vía por defecto para las rondas, 2026-11-30)
Las rondas de esta metodología corren por la SALA DE DEBATE del board (convergencia 3/3 del board + piloto verificado): expediente canónico único en disco (`~/workspace/board-arquitectura/debate/`), ensamblado por `programas/sala_debate.py` a 0 tok de Jarvis. Intervenciones crudas en el formato fundido (≤5 puntos × ≤15 palabras, actos PROPONE/APOYA/REFUTA/AJUSTA/FALTANTE/VOTO, citas por código); fuera de formato no entra. Panel web: ronda en lote paralelo con el consolidado compacto; IAs de API: leen el estado y emiten por script. R1 ciega; cierre por convergencia o arbitraje de Claude al turno 12; la convergencia se asienta como siempre en la skill dueña. Diseño completo: `~/workspace/board-arquitectura/files/sistema-board-v1.md` § Sala de debate.
