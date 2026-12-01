FRASE-VERIFICACION:

El llenado entrega el login del permiso más reciente, no el que se pide — el respaldo web de la cuenta de la revista se decide sin gesto nuevo.

Dictamen por alternativa

A) Restauración con account_hint — NO IDÓNEA para ejecutar hoy.
La solución aborda directamente la causa técnica, pero requiere una nueva tarjeta de autorización que identifique el login de TBP. Contradice la orden expresa de hoy: «no me pidan permisos». Puede prepararse, pero no ejecutarse.

B) Transferencia de sesión — NO IDÓNEA.
La evidencia descarta su viabilidad: no existe ninguna sesión viva de la cuenta TBP en otro perfil. No hay origen válido desde el cual transferirla. Insistir sería trabajo sin fundamento técnico.

C) Diseño compensatorio sin gesto — IDÓNEA CON AJUSTES.
Es ejecutable hoy y respeta las restricciones del dueño. Mantiene la API como vía operativa y establece una contingencia sin sesión web.
Ajuste exacto: el guardián debe distinguir entre: API operativa: publicación normal. API caída: pieza encolada, slot ABIERTO y aviso de escalación. Sesión web: no intentar recuperación ni publicación automática. Restauración: pendiente hasta una autorización futura que identifique expresamente la cuenta TBP. Debe quedar explícito que el aviso no equivale a una publicación ni autoriza cerrar el slot.

D) C + A estacionada — IDÓNEA.
Combina una solución operativa inmediata con una restauración técnica futura. Respeta la intervención única inicial y no exige un gesto adicional del dueño hoy.
Condición de implementación: A debe permanecer preparada, no ejecutarse automáticamente ante una autorización destinada a otra cuenta. La futura autorización debe identificar inequívocamente el login TBP.

Alternativa E
E) Contingencia API-first con restauración web condicionada y verificación de identidad.
Propongo formalizar C+D como un único protocolo de contingencia: La API sigue siendo el mecanismo principal. Ante una caída, se conserva la pieza en cola y el slot ABIERTO. Se emite aviso de escalación, sin publicar ni cambiar de cuenta. La restauración web queda preparada, sin ejecución. Cuando exista una autorización futura, se comprueba que el login entregado corresponde a TBP antes de habilitar cualquier operación.
Costo inmediato: Bajo; especificación y configuración
Costo futuro: Una autorización inicial del dueño
Riesgo: Respaldo web degradado mientras no exista autorización
Gesto del dueño hoy: No requiere
Gesto futuro: Sí, para recuperar la sesión web
La E no requiere una arquitectura adicional: formaliza los controles de seguridad y las condiciones de ejecución que D debe conservar.

Recomendación final
ADOPTAR HOY: D + controles de E
Adoptaría D, incorporando las verificaciones de identidad y los límites operativos de E. Es la alternativa que mejor satisface simultáneamente tres condiciones: Continuidad operativa de TBP mediante API. Respeto absoluto a la orden de no solicitar permisos hoy. Recuperación futura del respaldo web sin repetir el diagnóstico ni improvisar procedimientos. No sacrificaría la operación actual intentando resolver una contingencia que todavía no afecta las publicaciones.
Confianza: 97/100.
La confianza se refiere al dictamen sobre las alternativas según la evidencia del expediente; no constituye una verificación independiente de la implementación del guardián.

Chat: (enlace de sesión omitido en la copia del repo público por la compuerta de saneado)
