# Windows óptimo y seguro — la seguridad es el listón

## Reglas duras (evidencia: Microsoft, política oficial KB2563254 y documentación de Windows)
- **Nada de limpiadores de registro ni «optimizadores» de terceros**: Microsoft no los apoya y advierte que modificar el registro con esas utilidades puede obligar a reinstalar el sistema. El registro no se «limpia»; una clave solo se toca con respaldo citado, exportándola antes.
- **Todo cambio es reversible y va precedido de punto de restauración** (Protección del sistema → Crear) y de su anotación: qué se cambió, valor anterior, cómo se revierte. Sin punto de restauración no hay cambio.
- **Drivers solo por canales oficiales**: Windows Update o el instalador del fabricante (NVIDIA/AMD/Intel y el OEM del equipo); la versión instalada se verifica contra la publicada antes de declarar «driver correcto». Nada de «driver updaters» de terceros.
- **Debloat sobrio**: se desinstala desde Configuración → Aplicaciones lo preinstalado que no se usa; nada de scripts de debloat masivo que toquen servicios o registro sin registro de cambios.
- **Salud con herramientas del propio Windows**: DISM /RestoreHealth y luego `sfc /scannow` para integridad, chkdsk para el disco, Diagnóstico de memoria (mdsched) para la RAM, y revisión de programas de arranque antes de culpar al hardware.

## Los tres perfiles del programa
- **GAMER**: Game Mode activado (viene por defecto y Microsoft lo recomienda así), programación de GPU acelerada por hardware y optimizaciones para juegos en ventana según la página oficial de gaming de Microsoft, plan de energía de alto rendimiento mientras se juega, drivers gráficos del fabricante al día.
- **IA (estación local)**: drivers **Studio** del fabricante de la GPU (rama de estabilidad para cómputo/creación), memoria y disco verificados para modelos locales, y el protocolo interno de la casa para operar la estación local de IA.
- **OFICINA**: perfil sobrio — plan equilibrado, arranque mínimo, estabilidad y actualizaciones al día por encima de cualquier ajuste de rendimiento.

## Forma de trabajo
- Cada ajuste propuesto cita su respaldo (documentación de Microsoft o del fabricante, o dos fuentes independientes); lo que sea mito o costumbre de foro sin respaldo se lista como «no hacer», no se aplica.
- El programa que Sergio quiere construir hereda estas reglas como su spec de seguridad: perfiles aplicables y reversibles por separado, bitácora de cambios y chequeo de salud antes y después de aplicar un perfil.
