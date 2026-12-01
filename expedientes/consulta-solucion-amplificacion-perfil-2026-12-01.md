# Expediente — Solución definitiva: amplificación del perfil personal (2026-12-01)

FRASE-VERIFICACION: La página publicó a la hora y el perfil no salió en todo el día — la causa raíz es la sesión, no el contenido.

## El problema

The Buyer's Pulse publica en dos patas por pieza: la PÁGINA (vía Buffer) y la amplificación del PERFIL PERSONAL (post propio y/o repost vía el canal personal de Buffer, la pata del 50/50). El 2026-11-30 la página publicó a la hora por primera vez, pero la amplificación del perfil NO se publicó en todo el día. Ningún guardián lo cazó: lo detectó el propio dueño a las 12:41 PT.

## Por qué falló — cadena verificada (bandeja de salida y notas de corrida del 30-nov)

1. La sesión del perfil de navegador del canal personal de Buffer estaba MUERTA al momento de publicar la amplificación.
2. La única restauración autorizada vía el gestor de contraseñas dentro de ese perfil RESOLVIÓ A LA CUENTA EQUIVOCADA: la de la otra revista del grupo, verificado en pantalla. Patrón repetido del 29-nov: en dominios con varias cuentas, el relleno de credenciales resuelve siempre a la cuenta de la otra revista, nunca a la personal.
3. La puerta de cuenta hizo su trabajo: detuvo la salida sin publicar en la cuenta equivocada y sin segundo intento. El texto certificado quedó en el kit, listo, sin salir.
4. El mismo fallo ya había golpeado el 29-nov a otra pieza: la ventana del canal personal se quedó en el paso de ingreso y la tarea terminó sin completarlo.
5. Nadie detectó la AUSENCIA: los guardianes verificaban la página y lo que debía ocurrir, no la evidencia del enlace permanente del perfil. El cierre se daba por reporte de ejecución, no por evidencia externa.

## El piso ya instalado (detecta; NO es la solución que se pide)

Regla de cierre de slot con DOBLE ENLACE PERMANENTE (página Y perfil; cierre por defecto ABIERTO; guardián de ausencia a los +15 min; registro por slot), asentada en la skill de cola de publicación verificada y aprobada por este board el 30-nov. Eso caza la próxima ausencia, pero no resuelve la causa raíz: la sesión personal sigue muriendo y su restauración sigue resolviendo a la cuenta equivocada. No la repitan como respuesta.

## Lo que se pregunta — la solución DEFINITIVA

(a) ¿Cómo se mantiene viva y verificable la sesión del canal personal (su perfil de navegador) sin depender de restauraciones que resuelven a otra cuenta?
(b) ¿Qué ruta de publicación del perfil es inmune al problema multicuenta (sesión, API, otro canal), con la puerta de cuenta intacta?
(c) ¿Qué verificación previa — antes del primer slot del día — garantiza que la pata del perfil está operativa, y quién la corre?
(d) Si aun así falla un día, ¿cuál es la recuperación automática en la misma corrida, sin esperar a que el dueño lo note?

## Formato de respuesta

Primero la cita de la FRASE-VERIFICACION (prueba de lectura). Después, por cada pregunta (a)-(d): su solución propuesta en esquema compacto, con costo y riesgo declarados. Cierre: la ruta única que recomiendan si solo pudiera implantarse una, y su confianza (0-100).
