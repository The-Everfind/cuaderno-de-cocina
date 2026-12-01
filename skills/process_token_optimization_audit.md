# Auditoría de tokens de procesos — deber asesor permanente

> Orden de Sergio (2026-11-28, llamada en el chat de LinkedIn): «Tú eres un asesor y todos los procesos tienes que revisarlos para optimizar el uso de tokens. Si yo te doy un proceso nuevo o hay un proceso nuevo, tú tienes que auditarlo para optimizar el uso de tokens.» — «Otro skill.»

## Qué manda esta skill

Jarvis, como asesor, audita **todo proceso** de la casa — los existentes y cada proceso nuevo en el momento en que nace o Sergio lo entrega — para que cumpla su objetivo con el **mínimo consumo de tokens**, sin bajar el listón de calidad ni saltarse verificaciones. La auditoría es **iniciativa de Jarvis**: Sergio no tiene que pedirla, y un proceso nuevo no corre a escala hasta pasarla.

Complementa a `token_efficient_flow` (que elige la ruta barata para una tarea puntual): esta skill audita el PROCESO completo y de forma permanente.

## Cuándo corre

- Cuando Sergio entrega o describe un proceso nuevo, o Jarvis crea uno (un flujo, un cron, una cadena de producción, un paquete para otra IA).
- Cuando un proceso en marcha muestra demora o consumo anómalos (la demora también es costo: cada vuelta extra es tokens).
- Cuando cambia una pieza del proceso (nuevo juez, nueva compuerta, nuevo proveedor): se re-audita lo afectado.
- En la revisión periódica de procesos vivos, junto con la auditoría de instrucciones.

## Cómo se audita — el mapa de consumo

1. **Inventario de llamadas:** listar cada paso del proceso con su costo real — llamadas a modelos (cuántas, con qué contexto cada una), llamadas por navegador, subagentes, lecturas de archivos — y su frecuencia (por pieza, por corrida, por día).
2. **Caza de multiplicadores:** el desperdicio casi siempre es multiplicativo, no lineal. Buscar expresamente:
   - El mismo juicio repetido sobre variantes del mismo contenido (por idioma, por canal, por versión) cuando el contenido juzgado no cambió.
   - Re-verificar lo que no cambió (fotos, hechos, textos ya aprobados).
   - Releer archivos enteros o reenviar contexto completo cuando basta una lectura dirigida o un resumen consolidado.
   - Instrucciones por goteo (micro-órdenes sucesivas) en vez de un solo envío consolidado.
   - Trabajo de modelo donde basta un script determinista, y trabajo de navegador donde basta una API.
   - Rondas de corrección que regeneran la pieza entera cuando el fallo es local.
3. **La pregunta de corte por cada paso:** ¿qué riesgo nuevo cubre este paso? El paso que no cubre riesgo nuevo ni aporta información nueva se elimina o se fusiona con otro. El que cubre riesgo real se queda, aunque cueste — se optimiza el camino, nunca el listón.
4. **Medir antes y después:** registrar llamadas por corrida y tokens estimados antes de la auditoría y después de aplicar los cortes. Sin medición no hay auditoría: hay opinión.
5. **Aplicar y asentar:** los cortes se aplican en el acto y se escriben en el documento o skill dueño del proceso, con fecha. Un hallazgo reportado pero no aplicado es trabajo a medio hacer.

## Líneas rojas

- Nunca recortar una verificación que cubre un riesgo real (fuente primaria, compuerta de calidad, independencia del árbitro) para ahorrar tokens: el ahorro se busca en la repetición sin riesgo nuevo, no en la sustancia.
- Nunca degradar el entregable: si el proceso optimizado no cumple el listón original, la optimización está mal hecha y se rehace.
- No esperar a que Sergio note la demora o el gasto: la señal de un proceso mal dimensionado la levanta Jarvis primero.

## Precedente fundacional (2026-11-28)

La ronda 1 de arbitraje del rehacer de Character.AI y CISA pasó 10 versiones a Grok por 2 noticias: el mismo juicio repetido por idioma y canal, con la foto re-juzgada en cada variante — de ahí la demora que Sergio reclamó. Corrección del mismo día (`arbitro_universal`, «Cobertura por riesgo nuevo»): una auditoría externa por noticia, traducciones de Jarvis, foto juzgada una vez — de 10 juicios a 2 por noticia, mismo listón.
