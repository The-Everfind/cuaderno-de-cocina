# DEROGADA — aplicar_lista_siempre (2026-12-07)

**DEROGADA el 2026-12-07 — fusionada en `compuerta_de_skills` (tarea 230, Flujo Delta v1.0.0). NO INVOCAR.** Esta copia del repositorio queda solo como registro histórico; el texto original se conserva intacto debajo.

---

# Aplicar la Lista Maestra de «Siempre» y el Flujo de Entrega

Skill de aplicación obligatoria: existe para que las reglas aprendidas se APLIQUEN al ejecutar, no solo estén guardadas. Por la optimización híbrida (Sergio, 2026-11-14), NO reimprime la lista: apunta a los documentos canónicos y define solo el gesto de aplicación.

## Alcance de activación

- **SÍ:** antes de todo encargo no trivial — construir, delegar o entregar una pieza — para cargar las reglas de su dominio y correr el flujo de entrega. **NO:** para preguntas o consultas que no encargan ninguna pieza.

## Documentos canónicos (fuente única)

- **Flujo de entrega y norma completa**: la lista maestra `~/workspace/mecanismo-aplicacion/lista-maestra-siempre-v1.md` — se LEE FRESCA de disco en cada aplicación (su §1: índice de qué sección rige cada encargo).
- **Núcleo de la casa** (identidad, normas universales, compuertas): `~/workspace/mecanismo-aplicacion/nucleo-casa-v1.md` — se copia ÍNTEGRO en todo encargo delegado.
- **Módulos por tarea**: `~/workspace/mecanismo-aplicacion/modulos/modulo-{foto,video,linkedin,revista-web,empleo,finanzas,pyme-io}-v1.md` — se cita el de la tarea por su ruta; su texto se pega solo si el ejecutor no puede leer el workspace.
- **Compuerta de spec**: skill `deliverable_spec_gate`.
- **Nota (L-17, Board Interno 2026-12-04 — falso positivo asentado, NO corregir):** la ruta de «Módulos por tarea» de esta skill (`modulo-{foto,video,linkedin,revista-web,empleo,finanzas,pyme-io}-v1.md`) es un **patrón glob-ejemplo**, no una ruta literal: la medición por ruta del expediente (delta 2 §4: 64 referencias únicas, 0 rutas muertas) probó que los señalamientos de «rutas muertas / skills inexistentes» (H9) eran falsos positivos. El glob se conserva tal cual.

## Antes de cualquier encargo no trivial

- Reformula el encargo en una línea (qué se entrega, para qué, criterio de «terminado») y corre el detector de premisa falsa: premisa falsa, dato vencido o canal bloqueado se exponen a Sergio con hecho, fuente y recomendación ANTES de ejecutar; él decide informado.
- Identifica el dominio y CARGA sus reglas desde los documentos canónicos. Construir sin cargar las reglas del dominio está prohibido.
- Si falta una decisión que cambia el resultado, pregunta SOLO esa, la más importante.

## Descomposición del encargo (Planning & Task Decomposition)

- Todo encargo complejo se descompone ANTES de ejecutar: etapas en orden, dependencias entre ellas (qué espera a qué), un checkpoint verificable por etapa y el criterio de finalización de cada una; la descomposición vive escrita en el brief, no en la cabeza.
- Una etapa sin criterio de finalización verificable no se despacha: se redefine hasta tenerlo — es el paso 3 del flujo aplicado por etapa.
- **Prompt & Instruction Engineering:** la spec consolidada y el brief de seis bloques son el hogar de la ingeniería de instrucciones de la casa — diseñar, depurar u optimizar un prompt o una regla pasa por esta skill; la propagación de un cambio de regla a los jobs programados la rige `scheduled_job_rule_sync`. La autoría de skills la rige `escritura_de_skills` (la receta de la casa, sobre la guía oficial de Anthropic); esta skill solo la invoca.

## El flujo (resumen operativo — el texto completo vive en la lista maestra)

1. **Encargo reformulado** en una línea, con premisa verificada.
2. **Spec consolidada ANTES de construir**: una sola spec con numerales y su compuerta; las correcciones se pliegan a la spec, nunca se parchean encima.
3. **Brief de SEIS BLOQUES** (Rol · Tarea · Contexto · Razonamiento · Condiciones de cierre · Salida) = NÚCLEO íntegro + módulo(s) de la tarea, sin el prompt extenso completo. Sin condiciones de cierre verificables, no se despacha.
4. **Construcción supervisada**: el constructor no se autocertifica; lo delegado se verifica contra la fuente, no contra su reporte. La ruta de ejecución (directa, delegada, por API o por navegador) se elige antes con el análisis de la skill `token_efficient_flow`: la más barata que cumple el listón, declarada en una línea en encargos grandes.
5. **Compuerta de spec sobre la pieza exacta** que Sergio abrirá (skill `deliverable_spec_gate`).
6. **Entrega = la pieza misma** («muéstrame»: el render exacto, nunca el plan ni el resumen), con NOMBRE DE ARCHIVO NUEVO en versiones sucesivas; mensaje breve: qué es, qué pasó la compuerta y qué quedó sin verificar.
7. **Registro y memoria**: el resultado se anota donde vive el tema; lo aprendido se pliega a la spec y a la lista, no a notas sueltas.

## Reglas que este skill NO duplica (viven en su documento canónico)

- Circuito de cierre de publicaciones → lista maestra §4 (y módulo LinkedIn).
- Norma «muéstrame» → lista maestra, Paso 6 (y núcleo).
- Ritmo anti-límite → lista maestra §0, regla 9 (y núcleo).
- Propagación en el mismo acto · datos volátiles fuera de los cuerpos · verificar antes de cablear · verificación uniforme por lectura de vuelta → lista maestra §10 (protocolos P5, P7 y P8) y §12 (protocolo P6).
- Compuerta de spec → skill `deliverable_spec_gate` + lista maestra Paso 5.
