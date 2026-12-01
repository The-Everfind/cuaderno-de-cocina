# Segunda adenda — Limitaciones de Jarvis con las credenciales + pregunta del dueño: ¿un programa que lo supere? (2026-12-01)

FRASE-VERIFICACION: La restauración de una sesión muerta es el eslabón frágil de todo el sistema de publicación.

## Restricciones de diseño (hechos verificados, no negociables en la solución)

1. Jarvis trabaja con ingresos guardados a través de la BÓVEDA SEGURA, pero la bóveda guarda SOLO UN ingreso por dirección/sitio: un ingreso nuevo PISA al anterior. En sitios con varias cuentas (Buffer, webmail, Instagram, Google, X, TikTok, Bluesky, Pinterest) la bóveda no puede guardar las cuentas por separado.
2. Por eso los sitios multicuenta viven en el gestor de contraseñas, con una entrada por cuenta, y la sesión vive en el perfil de navegador de cada cuenta. Jarvis nunca ve ni teclea la contraseña en crudo: el ingreso lo resuelve el servicio de credenciales o el gestor.
3. Límite verificado en el navegador propio de Jarvis: si existe un ingreso de la bóveda para un dominio, el relleno usa SIEMPRE ese ingreso y no ofrece elegir el del gestor; en Buffer ha resuelto repetidamente a la cuenta de la otra revista aunque la publicación fuera de otra cuenta. Jarvis SÍ puede verificar a qué cuenta quedó abierta la sesión (leyendo la cuenta/organización en pantalla) y detener la salida si es la equivocada — la puerta de cuenta — pero NO puede forzar que el relleno elija otra cuenta.
4. Consecuencia práctica: si la sesión viva de un perfil muere, la restauración es el eslabón frágil de todo el sistema de publicación.

## Pregunta expresa del dueño al board

«Pregunta si puedes crear un programa, un script, para que supere ese problema.»

Es decir: ¿puede Jarvis construir un programa o script que supere esta limitación? Evalúen con opciones concretas, por ejemplo:

- Un script guardián de sesiones que verifique periódicamente que la sesión de cada cuenta de Buffer sigue viva en su perfil y a qué cuenta apunta, con alerta en minutos al morir.
- Una verificación automática previa al primer slot del día.
- Rutas de publicación por API con credenciales separadas por cuenta, fuera del navegador.
- Cualquier otra arquitectura que propongan.

## Formato por opción

Para cada opción que evalúen: (1) si es construible por Jarvis con las herramientas actuales; (2) qué necesita del dueño (gestos únicos, declarados); (3) costo; (4) riesgo para las cuentas; (5) si elimina la causa raíz o solo la detecta. Cierre con su opción recomendada y confianza (0-100). Esta adenda se cita con su propia FRASE-VERIFICACION y entra en el mismo veredicto de la consulta principal.
