# Catálogo de enrutamiento de tareas — v1 (board, 2026-11-30)

Base: las tareas que la casa ya hace, con su ruta experta. Validado por el board 3/3 con correcciones (Gemini, ChatGPT, Perplexity, 2026-11-30). Es un catálogo VIVO: tarea nueva sin ruta → el board define la mejor herramienta gratuita y verificable → queda asentada aquí y en el gestor → la próxima vez va directa, sin consultar.

## Mecanismo (3 piezas)
1. **Enrutador**: al recibir el encargo, Jarvis asigna la ruta de este catálogo. Sergio no dice con qué se hace.
2. **Compuerta de acción**: antes de ejecutar se comprueba disponibilidad, costo $0 y cuota de la ruta; si la principal falla dos veces, pasa al respaldo y el fallo queda registrado.
3. **Árbitro**: la salida se juzga igual que siempre; la disponibilidad de una herramienta nunca aprueba su resultado.

## Catálogo (tarea → ruta experta → respaldo)
| Tarea | Ruta experta | Respaldo |
|---|---|---|
| Publicación de noticias en LinkedIn | Buffer (sesión viva del perfil) | — (única ruta autorizada) |
| Caza de noticias e investigación | Tavily (búsqueda) → Firecrawl (extracción) en cadena | Perplexity (contraste y síntesis) |
| Verificación de hechos | Fuentes primarias + Firecrawl + auditor independiente | Tavily |
| Arbitraje de piezas | Cadena $0 de familias independientes (filtro previo) | Claude: veredicto final en piezas de cliente o riesgo alto y diseño de sistema |
| Redacción larga | Jarvis (hilo único) con Gemini web como motor | Segunda familia para auditoría |
| Traducción | Gemini + glosario de la casa | DeepSeek → revisión del árbitro |
| Presentaciones / decks | Constructor de presentaciones de la casa (Slides) | Canva → Gamma |
| Documentos y PDF nuevos | Flujo documental de la casa | Google Docs (editable) → Canva (solo visual) |
| Operaciones sobre PDF existente (extraer, unir, firmar) | Herramienta de PDF dedicada / script local | — |
| Infografías y piezas visuales | Flujo visual de la casa (estética de la casa) | Canva |
| Banners publicitarios | Canva | Adobe Express → Ideogram (texto exacto) |
| Imagen y foto generativa | FLUX (API) | GPU local (control e iteración) → Workers AI |
| Retoque fotográfico | Editor con capas y corrección tonal (por validar) | Flujo local |
| Video generativo | Google Flow / Veo 3.1 | Runway / Krea → GPU local ComfyUI (último recurso, clips cortos, modelos cuantizados) |
| Edición de video corto / redes | CapCut | DaVinci Resolve |
| Audio: transcripción | Whisper (Workers AI / GPU local) | Gemini multimodal |
| Audio: voz | Voz de la casa (TTS elegido) | ElevenLabs (no conectado) |
| Hojas de cálculo y datos propios | Sheets → Python local (análisis pesado) | — |
| Datos y medición de planes | Looker Studio + Sheets | Python local |
| Diagramas técnicos | Mermaid / Python (Matplotlib) | Figma |
| Código y programas | Flujo de programación de la casa + pruebas automatizadas | Segundo modelo independiente |
| Automatización entre apps | Scripts de la casa | n8n local (propuesto por el board) |
| Correo y agenda | Conectores Gmail / Calendar (borrador para aprobación) | — |
| Memoria y biblioteca de fuentes | Expediente canónico (Docs/disco) + índice | NotebookLM (consulta con citas) · Zotero/Obsidian (propuestos) |
| Razonamiento largo / muchos tokens | Google AI Studio (Gemini, cuota separada; sin datos de clientes) | DeepSeek · Qwen |
| Empleo: barrido de vacantes | Fuentes oficiales con filtro duro de la casa | — |
| Planes de marketing | Flujo del catálogo de servicios (mapa servicio → herramienta) | — |
| Envío de correos a suscriptores | Sistema propio SMTP de la casa | — (Resend prohibido) |
| Campañas de LinkedIn (invitaciones y mensajes) | LinkedIn web con cortacircuitos y topes de la casa | — |
| Monitoreo de comentarios y redes | Lectura web / Buffer | — |
| Altas de cuentas sociales | Navegador + 1Password (cuenta correcta por perfil) | — |
| Validación de arquitecturas TI | Flujo de validación de infraestructura de la casa | Segundo modelo |
| Barridos de sorteos y regalos | Navegador / API del organizador | — |
| Búsqueda y compra de productos | Conectores de compra de la casa | Navegador |
| Recordatorios y trabajos programados | Sistema de trabajos programados de la casa | — |
| Notas de voz y lectura en voz alta | TTS de la casa (voz elegida por Sergio) | — |

## Reglas del catálogo
- La tabla cambia solo con evidencia: salida comparada, costo y tiempo medidos.
- Ninguna ruta paga entra sin orden de Sergio (regla $0).
- Acciones que envían, publican o borran siguen exigiendo su autorización o la permanente registrada; el enrutamiento automático no la sustituye.
- Disenso registrado: Gemini propuso árbitros grandes primero; manda la regla $0 de la casa — cadena gratuita como filtro y Claude en lo crítico.
