# Adenda a la consulta Google Trends — objetivo y diseño del programa (2026-12-01)

Adenda al expediente `consulta-google-trends-revistas-2026-12-01.md`. Orden de Sergio en llamada (2026-12-01 ~09:59 PT): el dictamen del board debe incorporar este contexto y cerrar también el diseño del programa.

FRASE-VERIFICACION-ADENDA: «El programa recolecta y ordena la señal; la noticia la elige la corrida con sus compuertas.»

## El objetivo, en palabras de Sergio

Aumentar las VISTAS de las revistas con noticias FRESCAS y EN TENDENCIA, que vayan de acuerdo con la temática de cada revista. El peso está en **The Buyer's Pulse**; Auto Buyer's Pulse entra «no tanto» — mismo mecanismo, menor prioridad y solo dentro de su línea de autos.

## Segunda parte a dictaminar: el programa que automatiza el flujo

Una vez que el board fije el flujo y cómo se trabaja, Jarvis lo automatiza con un **programa propio que no use tokens** — mismo patrón que el Centinela de Sesiones de la casa: programa determinista (Python puro) que corre solo en cada pasada y deja la señal lista para la caza; la IA solo interviene donde el programa no puede (juicio editorial, verificación, producción). El dictamen debe cubrir el DISEÑO del programa:

- **Entradas sin API oficial:** la web de Trends (Trending Now por categoría/geografía y consultas en alza) — ¿qué mecanismo de lectura programática recomiendan, estable y dentro de los límites del proveedor, sin ráfagas? (Ritmo anti-límite de la casa: lotes pequeños, pausas, parada dura ante 429.)
- **Salida del programa:** una tabla de señal por pasada (tema · revista · geografía · volumen/tendencia · hora de lectura · consultas en alza) que la caza consume como insumo, sin gastar tokens en la recolección.
- **Frontera de decisión:** qué decide el programa (recolectar, filtrar por categoría/temática, ordenar por señal) y qué NO decide nunca (elegir la noticia, verificar, titular): eso queda en la corrida con sus compuertas.
- **Frecuencia:** alineada a las pasadas de caza vigentes (02:00 · 05:30 · 10:00 · 15:30 PT), sin llamadas extra innecesarias.

## Formato de respuesta de la adenda (se suma al del expediente)

1. Cita la FRASE-VERIFICACION-ADENDA, literal.
2. Dictamen del diseño del programa: PASA · PASA CON AJUSTES (cada ajuste exacto) · NO PASA, con motivos.
3. El mecanismo de lectura programática que recomiendas, con sus parámetros de ritmo anti-límite concretos.
4. La frontera de decisión programa/corrida: ¿la del borrador está bien puesta? ¿Qué moverías y por qué?
5. Cierra con tu confianza 0-100 para esta adenda.
