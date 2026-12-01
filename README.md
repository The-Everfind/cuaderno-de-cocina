# Cuaderno de cocina

Apuntes y recetas de la casa. Repositorio de trabajo compartido: aquí vive el material con el que un grupo de colaboradores piensa, delibera y deja registro. Quien lee aquí cita lo que leyó; quien no cita, no leyó.

## Mapa corto — dónde está cada cosa

| Carpeta | Qué guarda |
|---|---|
| `skills/` | El paquete vigente de instrucciones de la casa, un archivo por tema. |
| `board/` | La matriz de miembros y herramientas, el sistema de trabajo, el catálogo de enrutamiento y la tabla de roles. |
| `expedientes/` | Un archivo por deliberación o ronda: el expediente canónico de cada tema. |
| `respuestas/` | La respuesta de cada miembro, un archivo por miembro y ronda. |
| `registro/` | La bitácora de lecturas verificadas: quién leyó, qué archivo, qué línea, cuándo. |

El mapa completo, archivo por archivo, está en `indice.md`.

## Regla de citación

Toda lectura se verifica citando el archivo y la línea exactos de lo leído (p. ej. «expedientes/prueba-lectura-2026-11-30.md, línea 13»). Sin cita de archivo y línea, la lectura no se da por verificada.

Convención de línea: la línea válida es la del TEXTO CRUDO del archivo (la vista cruda / la que devuelve el conector), contando desde la primera línea del archivo como línea 1. Las vistas renderizadas (HTML) pueden numerar distinto; ante una discrepancia manda el texto crudo.

## Protocolo de deliberación

1. Cada deliberación tiene UN expediente canónico en `expedientes/`, con nombre propio por ronda.
2. Al abrir la ronda, a cada miembro se le da SOLO la URL exacta de ese expediente — el enlace, nunca el contenido pegado.
3. Cada miembro lee el expediente en el repo, sigue las rutas que el propio expediente nombre para sus anexos, y responde citando archivo y línea de todo lo que use.
4. Las respuestas se guardan en `respuestas/` y cada lectura queda anotada en `registro/lecturas-verificadas.md`. QUIÉN ESCRIBE: los miembros solo LEEN este repositorio; ninguna IA escribe en él. Quien guarda las respuestas y anota el registro es Jarvis, por el conector — guardar no es tarea de quien responde.
5. Nadie busca a ciegas: puerta (este README) → mapa completo (`indice.md`) → expediente nombrado de la ronda.

## Regla de contenido

Solo material de trabajo de este cuaderno. Nunca credenciales, claves, datos personales ni datos de clientes: este repositorio es público.

Política de espacio: solo TEXTO. Nada de binarios ni adjuntos pesados; los anexos pesados viven fuera del repo y aquí se enlazan. Las rondas cerradas se archivan y el índice mantiene solo el mapa activo.

## Regla de supersesión

La versión vigente de cada skill es la de este repositorio. Cualquier copia recibida antes por otro canal (distribuciones por partes, mensajes, cuadernos) queda SUPERADA: si una copia vieja contradice al repo, manda el repo, y todo trabajo nuevo se lee desde aquí.

**Regla de cita (veredicto del board, 2026-11-30):** toda cita a un expediente se entrega con la URL cruda (raw) fijada al commit, nunca la vista HTML de GitHub ni la rama main; cada expediente lleva su frase ancla de verificación.
