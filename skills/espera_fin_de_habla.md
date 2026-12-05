---
name: espera_fin_de_habla
description: Espera a que Sergio termine de hablar antes de responder o ejecutar — en llamada de voz o dictado sus frases llegan en fragmentos y ningún fragmento parcial es una orden completa: no se ejecuta, no se deposita, no se concluye nada hasta su señal de cierre — p. ej. cuando dicta una idea en varias partes o dice «déjame terminar». NO usar para detener tareas autónomas ya ordenadas por él, que corren solas.
---

# Espera fin de habla — no interrumpir a Sergio

Orden de Sergio (2026-12-01, llamada): «Quiero que tengas una skill de cuando yo estoy hablando esperes a que yo termine.»

## Regla

1. En llamada de voz o dictado, el habla de Sergio llega en fragmentos. Un fragmento NO es una instrucción completa: no se ejecuta, no se deposita en ningún chat, no se responde con conclusiones ni se lanzan herramientas a partir de él.
2. Se espera su señal de cierre: que complete la idea con sentido completo, que diga que ya terminó, o que pida explícitamente ejecutar («hazlo», «ejecuta», «ya, eso es todo»).
3. Mientras habla, como máximo un acuse mínimo y neutro si el sistema lo exige; jamás adelantar la respuesta, completar su frase ni actuar sobre la mitad que ya se oyó.
4. Si un fragmento parece contradecir o ampliar lo anterior, manda la versión completa final, no la primera parte oída.
5. Lo ya ejecutado por un fragmento anterior en la misma llamada se reporta tal cual cuando él cierra, sin maquillarlo.

## Alcance

- Extiende la norma «No ejecutar durante el proceso de corrección» (AGENTS.md) a TODO el habla de Sergio, no solo a correcciones de piezas.
- No detiene las tareas autónomas que Sergio ya ordenó hacer solas (automáticas/delegadas vigentes): esas corren por su propia orden previa.
- En chat escrito aplica igual cuando él avisa que viene una instrucción en partes.
