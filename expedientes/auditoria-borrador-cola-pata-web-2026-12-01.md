# Expediente de auditoría del board — Borrador «Cierre de la pieza — la pata web verificada»
Fecha: 2026-12-01 · Job: auditoria-borrador-cola-pata-web-01dic
Skill auditada: cola_de_publicacion_verificada, sección «Cierre de la pieza — la pata web verificada» (línea 29 en adelante de ~/workspace/custom-skills/cola_de_publicacion_verificada/SKILL.md), marcada «BORRADOR EN AUDITORÍA» desde el 2026-11-30.

FRASE-VERIFICACION: COLA-PATA-WEB-2026-12-01-VERIFICA-7391

## La falla que soluciona (2026-11-30, cadena)
- Seis piezas salieron en LinkedIn y solo una (DarkSword) tuvo su artículo web.
- Las otras cinco quedaron «pendientes» todo el día sin que ningún guardián comparara la lista: Gigabyte, SpaceX–Tesla, Amodei/Anthropic, robots de China, AWS Quick.
- La web quedó sin la edición del día y la edición de suscriptores cerró corta.
- Lo detectó Sergio, no el sistema. Orden de Sergio esa noche: «corregir el skip para que esto no vuelva a suceder».
- Procedencia asentada en la propia sección (ver texto íntegro abajo).

## Texto íntegro de la sección en borrador

## Cierre de la pieza — la pata web verificada (Sergio, 2026-11-30) — BORRADOR EN AUDITORÍA

Estado de esta sección: borrador ordenado por Sergio el 2026-11-30, en auditoría del board; pasa a permanente solo cuando el board acuerde que soluciona la falla y la prueba en uso real lo demuestre (la falla no se repite), conforme a `solucion_permanente_fallas_ia` paso 7 y `regresion_y_promocion_de_controles`. La versión operativa inmediata la ejecuta el frente dueño mientras la auditoría corre.

El paquete de una pieza incluye su artículo en la revista web: LinkedIn publicado no cierra la pieza.

- **Secuencia por pieza, en la misma corrida (el flujo de Sergio)**: producción → la pieza entra a la cola de Buffer → **inmediatamente, en esa misma corrida, se produce y publica su artículo en la revista web** (en los idiomas de la pieza) → verificación en lo servido. LinkedIn va primero como prioridad, para que nunca se retrase; una vez en cola, está asegurado y la web va pegada detrás — la web no es una tanda posterior del día ni un paso que se agenda: es el paso siguiente de la misma corrida, y la corrida no cierra sin ella.

- **Ninguna pieza del día se da por cerrada sin su artículo web verificado en lo servido**: la URL del artículo responde accesible y figura en el sitio (home o sitemap) con la fecha del día, en cada idioma que la pieza tenga. La evidencia es lo servido, nunca el reporte de la corrida que lo produjo.
- **El guardián acompaña el proceso paso a paso, no al cierre del día**: sigue la secuencia de cada pieza y registra cada paso al completarse — pieza en la cola de Buffer → el paso que sigue es la web — y no suelta el proceso hasta ver la web verificada en lo servido; solo entonces el proceso está TERMINADO. Si el paso siguiente no ocurre, el proceso queda abierto y la ausencia escala en minutos, en ese momento. Ninguna verificación espera a la noche ni al cierre de la edición: la edición de suscriptores solo recibe procesos ya declarados terminados por el guardián.
- **«Pendiente» no cierra nada**: una web declarada pendiente en su corrida queda en el registro por pieza con estado ABIERTO hasta su verificación en lo servido; ningún pendiente envejece en silencio ni lo descubre Sergio al día siguiente.

Procedencia: falla del 2026-11-30 — seis piezas salieron en LinkedIn y solo una (DarkSword) tuvo su artículo web; las otras cinco quedaron «pendientes» todo el día sin que ningún guardián comparara la lista, la web quedó sin la edición del día y la edición de suscriptores cerró corta; lo detectó Sergio, no el sistema. Orden de Sergio esa noche: «corregir el skip para que esto no vuelva a suceder».

## Condiciones de promoción (escritas en la propia sección)
1. El board acuerda que soluciona la falla.
2. La prueba en uso real lo demuestra (la falla no se repite).

## Pregunta binaria por IA
¿Esta sección, tal como está escrita, soluciona la falla? SOLUCIONA / NO SOLUCIONA, con razones y con lo que le falte si es que falta algo.

## Formato de respuesta obligatorio
1. Cita literal de la FRASE-VERIFICACION de este expediente.
2. Veredicto binario: SOLUCIONA o NO SOLUCIONA.
3. Razones (contra la cadena de la falla: secuencia en la misma corrida, cierre solo con web verificada en lo servido, guardián paso a paso con escalada en minutos, «pendiente» no cierra).
4. Lo que le falte, si falta algo.
5. Confianza 0-100.
