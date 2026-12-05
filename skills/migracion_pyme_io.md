# Migración de Pyme IO — sistema de traslado seguro entre proveedores

Sistema de migración de Pyme IO: la portabilidad entre proveedores sin caída como requisito de nacimiento del sistema y el traslado seguro según mejores prácticas, con la data de los clientes como lo intocable — p. ej. «migra Pyme IO de Google a otro proveedor» o «¿el despliegue nuevo cumple lo necesario para poder mudarlo mañana?». NO usar para respaldos rutinarios sin traslado (rige `seguridad_procesos_criticos`) ni para construir módulos (rige `product_programming`): esta skill manda sobre el diseño portable y sobre todo traslado.

## La regla

- Orden de Sergio (2026-12-01): «debería estar listo para poder mover de proveedor sin que se caiga» · «la creación del sistema ya tiene que estar planificada de acuerdo a ese plan» · «guárdalo en un skill que sea para un sistema de migración de Pyme IO».
- El procedimiento canónico, completo y vigente es el runbook: `~/workspace/goals/management-software-for-peruvian-pymes/hidden_files/migracion-entre-proveedores-runbook-2026-12-01.md`. Esta skill fija las normas que activan y gobiernan; el detalle paso a paso se lee ahí, no se recita de memoria ni se copia aquí.
- La data del aplicativo es sumamente valiosa (Sergio, 2026-12-01): un traslado que pierde data de clientes es el fracaso que todo este sistema existe para impedir. Lo caro no es el plan — el doble anfitrión por unos días cuesta unos pocos dólares —; lo caro es perder la información.

## Portabilidad desde la creación (nacer migrable)

Todo despliegue de Pyme IO cumple desde su primera versión las reglas R1–R7 del runbook (§1); en síntesis:

1. Imágenes idénticas en todo proveedor: entre anfitriones solo cambian configuración y datos, jamás código ni imágenes.
2. Nada propietario de un proveedor en la ruta crítica; lo propietario solo en el borde y con salida estándar documentada.
3. La base de datos viaja con el stack como contenedor; si por excepción es gestionada, su volcado lógico estándar se produce por programa como parte de los respaldos.
4. Credenciales y llaves solo en el panel de configuración de la empresa y en el mecanismo de secretos del despliegue — nunca en imágenes, código ni compose.
5. Los datos viajan por vía lógica en formatos abiertos (respaldo JSON por empresa + paquete de configuración + volcado estándar); nunca se copian archivos crudos de volúmenes.
6. DNS bajo control propio, con TTL bajo (referencia 300 s) aplicado 24–48 h antes de todo corte.
7. Despliegue desde el paquete de contenedores y el runbook, nunca instalado a mano.

## El traslado seguro (normas no negociables)

Toda migración corre las fases 0–6 del runbook (§2) con estas compuertas:

1. **Ningún paso destructivo:** el origen no se modifica, no se apaga ni se borra hasta que el destino esté verificado y la ventana de reversa haya cerrado con aprobación de Sergio.
2. **Respaldo probado antes de mover nada:** respaldo completo fresco + restauración de prueba de ese respaldo; respaldo no restaurado = respaldo no válido, y sin él la migración no arranca.
3. **Copia inmutable fuera de ambos proveedores** antes del traslado (el 3-2-1 aplicado a la propia migración).
4. **Ensayo antes que producción:** primero con datos de prueba, después con una copia; la migración real solo pasa con el ensayo aprobado.
5. **Cuadre total antes del corte:** conteos de registros y totales de control (clientes, productos, documentos, saldos) idénticos entre origen y destino, con acta; si no cuadra, no hay corte.
6. **Compuertas seguir/no seguir** con criterios de aborto y reversa definida por etapa; la reversa concilia lo escrito en destino — nunca pierde operaciones ya hechas por el cliente.
7. **El origen queda en solo lectura 30 días** tras el corte; su baja exige la ventana cerrada sin incidentes y la aprobación de Sergio.

## Ensayo de aceptación

1. La primera migración real es el ensayo: anfitrión inicial → segundo anfitrión, con los datos del piloto, cronometrado y registrado por fases (runbook §3).
2. Hasta que el ensayo pase y quede registrado, todo reporte declara la portabilidad como **«diseñada, no probada»** — nunca como lista.
3. El ensayo se repite cuando cambie una pieza estructural del stack (motor de base, forma de despliegue, servicios base).

## Límites

- No reemplaza a `seguridad_procesos_criticos` (política de respaldos y procesos críticos) ni a `product_programming` (cómo se construye): las cita y las gobierna solo en lo que toca al traslado.
- Las fricciones vigentes del paquete actual contra estas reglas viven en el runbook (§4) y se cierran ahí; esta skill no mantiene una segunda lista.
- Ninguna migración real se ejecuta sin la ventana de corte aprobada por Sergio.
