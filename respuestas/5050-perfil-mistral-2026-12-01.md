# Mistral — chat.mistral.ai/work/[id-de-sesion-omitido] (NOTA DE FIDELIDAD: Mistral NO citó la FRASE-VERIFICACION primero; su respuesta abre directo en «2. Dictamen por opción» sin sección 1) — confianza 88/100

FRASE-VERIFICACION: «Sin texto de perfil no hay kit: la corrida que omite la pata queda abierta y escala en la misma corrida.»

## Dictamen por opción

(a) Compuerta en verificar_kit.py — ADOPTAR CON AJUSTES: es la capa determinista correcta; el dictamen ya sabía («Sin texto de perfil en este kit») y aun así cerró — la compuerta convierte ese texto en fallo duro. Ajuste exacto: no aceptar «desviación expresa asentada con causa» como equivalente a aprobación si la causa es de capacidad (p. ej. «no hubo sesión web»), porque el expediente demuestra que la capacidad existía (tres posts de perfil esa misma mañana). La desviación solo es válida si es decisión de producto explícita, firmada y con pieza de reemplazo programada; si no, KIT BLOQUEADO — PATA DE PERFIL PENDIENTE, nunca APROBADO. (Qwen/Mistral añaden: verificar además que el texto no sea copia del de página y tenga longitud mínima ≥ 120 caracteres; Mistral añade «y pasar el arbitraje».)

(b) Paso numerado no omitible — ADOPTAR CON AJUSTES: capa de flujo correcta en principio. Ajuste exacto: el paso por sí solo es texto de skill y ya falló dos veces en tres días; debe ser un gate de cierre respaldado por check de script: la corrida solo pasa a CERRADA si el registro de patas muestra página Y perfil para cada pieza del día; si falta una, queda ABIERTA y escala en la misma corrida.

(c) Guardián con cruce página-vs-perfil — ADOPTAR CON AJUSTES: por sí solo es detección, no imposibilidad. Ajuste exacto: debe bloquear el cierre (integrado con b) y disparar la escalada como titular en la misma corrida, no en la siguiente; su alerta incluye el par faltante exacto (pieza, día, pata) y el estado de la corrida.

(d) Registro a nivel Centinela — ADOPTAR (Mistral: ADOPTAR CON AJUSTES — única fuente de verdad con producida, programada, permalink y timestamp por pata, fail-closed sin entrada, y escritura atómica por pata): es la fuente de verdad que hace verificables (a), (b) y (c); prerrequisito, no opcional.

## Mecanismo combinado

Registro Centinela (d) — fuente de verdad. Compuerta verificar_kit.py (a) — consulta el registro; sin pata de perfil registrada y arbitrada, el estado máximo es BLOQUEADO. Gate de cierre (b) — la corrida solo pasa a CERRADA si el registro muestra ambas patas para todas las piezas del día. Guardián de cruce (c) — al cierre de cada corrida y como titular; cualquier asimetría bloquea el cierre y escala como titular.

Por qué la omisión se vuelve imposible: «APROBADO» y «CERRADA» dejan de ser afirmaciones del texto y pasan a ser derivados del registro Centinela. Si la pata no existe en el registro, (a) no puede producir APROBADO y (b) no puede producir CERRADA; la omisión se vuelve no representable en el estado del sistema.

## Cableado exacto y listo para aplicar

Skill — cuerpo de las cazas (paso numerado no omitible):

```
PASO N (GATE DE CIERRE — NO OMITIBLE):
Antes de declarar la corrida CERRADA o el kit APROBADO, ejecutar:
  python verificar_kit.py --pieza <ID> --dia <YYYY-MM-DD> --requiere-patas pagina,perfil
Si la salida no es AMBAS_PATAS_OK:
  - estado del kit = KIT BLOQUEADO — PATA DE PERFIL PENDIENTE
  - estado de la corrida = ABIERTA
  - emitir ESCALADA EN LA MISMA CORRIDA (titular) con pieza, día y pata faltante
  - PROHIBIDO escribir "completa", "aprobado" o "cerrada"
La desviación expresa solo es válida si incluye: decisión de producto firmada,
causa distinta de capacidad, y pieza de reemplazo programada con permalink.
```

Check de script — verificar_kit.py:

```python
def estado_kit(pieza, dia):
    patas = centinela.leer_patas(pieza, dia)  # {'pagina': ..., 'perfil': ...}
    if not patas.get('pagina'):
        return 'KIT_BLOQUEADO_SIN_PAGINA'
    if not patas.get('perfil'):
        return 'KIT_BLOQUEADO_PATA_PERFIL_PENDIENTE'  # nunca APROBADO
    if not (patas['pagina'].programada and patas['perfil'].programada):
        return 'KIT_BLOQUEADO_PROGRAMACION_INCOMPLETA'
    return 'KIT_APROBADO'
# La función que escribe el estado final de corrida DEBE llamar estado_kit()
# y abortar el cierre si el retorno empieza por 'KIT_BLOQUEADO'.
```

Cláusula de cron — guardián de cruce:

```
CRON: al final de cada corrida de caza (y cada 15 min durante la ventana):
  ejecutar guardian_cruce.py --dia $(date +%F)
  para cada pieza del dia:
    si existe pagina y no existe perfil (o viceversa):
      - bloquear cierre de corrida (exit 1)
      - publicar ALERTA TITULAR: "PIEZA <ID> SIN PAR <pata> — <dia> — corrida ABIERTA"
      - escalar en la misma corrida al canal de board
  si todas las piezas tienen ambas patas: permitir cierre
```

Registro Centinela — esquema mínimo:

```
centinela.patas: { pieza_id, dia, pata: 'pagina'|'perfil',
                   estado: 'producida'|'programada', permalink, ts }
# Indice unico (pieza_id, dia, pata) — impide duplicados y permite el cruce exacto.
```

Confianza: 88/100 — alta en el diseño: la combinación registro→compuerta→gate→guardián elimina el camino de código que hoy permite cerrar sin perfil, y el caso del 2026-12-01 (capacidad existente, omisión de corrida) queda cubierto porque la compuerta no acepta causas de capacidad como desviación. No es 100 porque depende de la escritura atómica del registro Centinela y de que el cierre use exclusivamente estado_kit(); auditar en la primera semana.
