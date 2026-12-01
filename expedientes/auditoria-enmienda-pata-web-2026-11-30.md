# Expediente — auditoría de la enmienda «pata web verificada»

Fecha: 2026-11-30 · Frente: Equipo de IAs · Tipo: consulta por repositorio

## La falla que origina la enmienda (verificada)

El 2026-11-30, seis piezas de The Buyer's Pulse salieron en LinkedIn y solo una tuvo su artículo en la revista web; las otras cinco quedaron «pendientes» todo el día, ningún guardián comparó la lista, la web quedó sin la edición del día y la edición de suscriptores cerró corta (1 noticia, mínimo 4). Lo detectó Sergio, no el sistema.

## El borrador a auditar

Sección «Cierre de la pieza — la pata web verificada» en la skill `cola_de_publicacion_verificada` (texto vigente en el repositorio): secuencia por pieza en la misma corrida (producción → cola de Buffer → inmediatamente la web → verificación en lo servido) y guardián que acompaña el proceso paso a paso — registra Buffer, espera la web, y solo declara «proceso terminado» con la web verificada en lo servido; si el paso siguiente no ocurre, la pieza queda abierta y escala en minutos.

## Lo que se pide al board

1. ¿La enmienda soluciona la falla en su causa raíz, o deja una vía de escape?
2. ¿El mecanismo de cumplimiento es comprobable por máquina o depende de memoria del modelo?
3. Veredicto por IA: ADOPTAR / ADOPTAR CON CAMBIOS / RECHAZAR, con los cambios exactos si aplica.

La permanencia de la enmienda exige además la prueba en uso real: la primera pieza producida bajo la regla, con el guardián declarando el proceso terminado solo tras la web verificada.
