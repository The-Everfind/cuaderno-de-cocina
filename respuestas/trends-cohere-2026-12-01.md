# Respuesta del board — Cohere (API, command-a-03-2025) — Consulta Google Trends 2026-12-01

### **Respuesta al Expediente**

**FRASE-VERIFICACION:** «La señal no manda: Trends pondera entre verificadas, nunca sustituye la verificación ni la línea editorial.»

**Dictamen:** PASA CON AJUSTES.  
**Ajustes:**  
1. **Clarificar el umbral mínimo de señal** en la pregunta (c) con cifras concretas.  
2. **Especificar el diseño de medición** en (d) para evitar sesgos.  

**(a) ¿La señal de Trends suma sin degradar el flujo v3?**  
Sí, la señal de Trends suma al identificar temas en alza que ya están siendo buscados, lo que puede aumentar la relevancia y atractivo de las piezas. Se gana en **frescura** y **alineación con la demanda actual**. Sin embargo, se puede perder si la señal prioriza temas efímeros o fuera de la línea editorial, lo que requeriría un filtro estricto.  

**(b) Riesgos:**  
- **Picos efímeros:** Temas que suben y caen rápidamente (ej. deportes, celebridades) pueden distraer de la línea editorial.  
- **Sesgos por país/idioma:** Trends puede priorizar temas populares en una geografía pero no relevantes para otras.  
- **Búsqueda vs. lectura:** Un tema muy buscado no siempre es atractivo para leer.  
**Mitigación:** Filtrar por universo de marcas/línea editorial (Adenda 3) y exigir persistencia de la curva (pregunta c).  

**(c) Umbral mínimo de señal:**  
- **Volumen:** Mínimo de 100 búsquedas por hora en al menos 2 geografías clave.  
- **Persistencia:** Curva ascendente durante al menos 2 horas consecutivas.  
- **Geografías:** Presente en al menos 3 de las 5 geografías prioritarias (ES, PT/BR, PE, MX, US).  
- **Ventana de horas:** Signal válida solo si se detecta entre 02:00 y 15:30 PT.  

**(d) Medición sin autoengaño:**  
- **Muestra mínima:** 20 piezas con señal y 20 sin señal por semana.  
- **Variables de confusión:** Controlar por día de la semana, hora de publicación y temática.  
- **Criterio de corte:** Si las piezas con señal no superan en un 15% el engagement (impresiones/clics) de las sin señal en 4 semanas consecutivas, descartar el flujo.  

**Confianza:** 90/100  

---

### **Respuesta a la Adenda 1**

**FRASE-VERIFICACION-ADENDA:** «El programa recolecta y ordena la señal; la noticia la elige la corrida con sus compuertas.»

**Dictamen del diseño del programa:** PASA CON AJUSTES.  
**Ajustes:**  
1. **Añadir verificación de errores 429** con reintentos y parada dura.  
2. **Incluir un log de actividad** para monitorear el rendimiento del programa.  

**Mecanismo de lectura programática:**  
- **Herramienta:** Selenium con Chrome headless para simular la navegación humana.  
- **Ritmo anti-límite:** Lotes de 5 solicitudes cada 10 minutos, pausa de 30 segundos entre lotes. Parada dura si se detecta un 429, reintento después de 5 minutos.  

**Frontera de decisión:**  
La frontera está bien puesta. El programa se encarga de recolectar, filtrar por categoría/geografía y ordenar por señal. La corrida (IA) decide la noticia, verifica y titula, respetando las compuertas editoriales.  

**Confianza:** 95/100  

---

### **Respuesta a la Adenda 2**

**FRASE-VERIFICACION-ADENDA-2:** «La señal vive donde la caza ya mira: un bloque de Tendencias en el panel de prensa, sin superficie nueva.»

**Dictamen de superficie:** CONFIRMAR EL PANEL.  
**Columnas mínimas del bloque Tendencias:**  
1. Tema en alza  
2. Revista/zona  
3. Volumen o fuerza de la señal  
4. Hora de lectura  
5. Consultas en alza asociadas  

**Confianza:** 100/100  

---

### **Respuesta a la Adenda 3**

**FRASE-VERIFICACION-ADENDA-3:** «La señal solo pesa dentro del universo: marca y línea de cada revista mandan sobre el volumen.»

**Dictamen del universo de marcas:** CONFIRMAR.  
El universo de marcas para ambas revistas está completo y alineado con sus líneas editoriales.  

**Confianza:** 98/100  

---

**Resumen de confianzas:**  
- Expediente: 90/100  
- Adenda 1: 95/100  
- Adenda 2: 100/100  
- Adenda 3: 98/100  

**Confianza general:** 95/100
