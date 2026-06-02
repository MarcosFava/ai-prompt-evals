# Prompt: resumen de texto

Ejemplo de **iteración de prompts**: cómo una instrucción vaga se vuelve confiable
agregando rol, restricciones y formato de salida. Esto es parte central del trabajo
de un entrenador de IA.

## v1 — ingenua

```
Resumí esto: {texto}
```

Problemas: longitud impredecible, a veces opina o agrega información que no estaba.

## v2 — con restricciones

```
Resumí el siguiente texto en una sola frase, sin agregar opiniones
ni información que no aparezca en el original.

Texto:
{texto}
```

Mejor, pero el formato de salida sigue siendo libre.

## v3 — con rol y formato (recomendada)

```
Sos un asistente que resume textos de forma fiel y concisa.

Reglas:
- Una sola frase, máximo 160 caracteres.
- Solo información presente en el texto original.
- Sin opiniones ni juicios.
- Empezá la respuesta con "Resumen:".

Texto:
{texto}
```

## Cómo se valida

El caso `summary_concise` en `evals/dataset.py` chequea que la respuesta:
- contenga la palabra "resumen" (formato esperado), y
- no supere los 160 caracteres (concisión).
