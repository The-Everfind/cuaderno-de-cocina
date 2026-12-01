# Consulta al board — La pata de perfil del 50/50 se cae por omisión de la corrida (2026-12-01)

Orden de Sergio (2026-12-01 09:35 PT): «Manda ese problema al board, para que lo solucione.» Sergio queda fuera del flujo: el board resuelve y el resultado se aplica.

FRASE-VERIFICACION: «Sin texto de perfil no hay kit: la corrida que omite la pata queda abierta y escala en la misma corrida.»

## El problema (hechos verificados en el registro, no opiniones)

La pata de perfil del 50/50 se sigue cayendo por omisión de la corrida, y quien la detecta es Sergio, no el sistema. Es la segunda vez en tres días.

### Caso de hoy (2026-12-01)

- La caza de las 05:30 PT produjo el kit Nvidia Kyber Galaxy SOLO con textos de página (EN·ES·PT). Su propio dictamen asentó, textual: «Sin texto de perfil en este kit».
- La corrida cerró la pieza como KIT APROBADO, programó la página (ES·PT enviados 07:30 PT · EN 08:30 PT) e hizo la web ×3 — y nunca produjo ni programó la versión de perfil.
- NO hubo bloqueo técnico: la ruta de perfil estaba disponible y esa misma mañana salieron tres posts de perfil por la sesión web personal (02:37 · 02:54 · 02:55 PT).
- Sergio lo detectó en persona a las 09:33 PT, preguntando por qué no había nada nuevo en su cuenta. El cierre tardío quedó en marcha por el frente de LinkedIn (texto producido, en arbitraje).

### Precedente (2026-11-30)

La misma brecha — Sergio: «en el cincuenta cincuenta no has publicado nada. En mi cuenta personal» — y aquella vez la escalada al board además se quedó incompleta; Sergio lo corrigió («Recuerda que yo no entro en el flujo»).

### Reglas vigentes que NO bastaron

- Mezcla 50/50 reactivada el 2026-11-26.
- Regla «publica» = paquete completo (página + amplificación de perfil).
- Cierre de slot con doble permalink (página Y perfil), fijado por el propio board el 2026-11-30 en la skill cola_de_publicacion_verificada.

La norma existe; la corrida la omitió y ningún control lo impidió ni lo gritó en la misma corrida.

## Lo que se pide

Un mecanismo que haga esta falla **IMPOSIBLE**, no solo detectable, con la capa determinista primero. Evaluar y combinar, con dictamen, estas candidatas:

- **(a)** Compuerta en verificar_kit.py: ningún kit se declara APROBADO sin el archivo de texto de perfil presente y arbitrado (o una desviación expresa asentada con causa).
- **(b)** Paso numerado no omitible en el cuerpo de las cazas: sin pata de perfil producida/programada, la corrida queda ABIERTA y escala en la misma corrida, nunca cierra «completa».
- **(c)** Guardián con cruce página-vs-perfil por pieza y día, con alerta como titular ante la primera pieza sin su par.
- **(d)** Registro a nivel Centinela de las patas por pieza.

## Formato de respuesta (obligatorio)

1. Cita primero la FRASE-VERIFICACION, literal.
2. Dictamen por opción (a), (b), (c) y (d): ADOPTAR · ADOPTAR CON AJUSTES (nombrando el ajuste exacto) · RECHAZAR, con motivos.
3. El mecanismo combinado que propones: qué capas, en qué orden, y por qué con eso la omisión se vuelve imposible y no solo detectable.
4. El cableado exacto y listo para aplicar de tu mecanismo: texto de skill, check de script o cláusula de cron, según corresponda — redactado, no descrito.
5. Cierra con tu confianza 0-100.
