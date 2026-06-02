# ai-prompt-evals

Mini-framework en Python para **evaluar respuestas de modelos de lenguaje (LLMs) con rúbricas**.

Pensado para mostrar el trabajo de un **entrenador de IA**: definir criterios de calidad claros, aplicarlos de forma consistente y reproducible, y obtener un *scorecard* comparable entre modelos o entre versiones de un prompt.

Corre **sin API key** gracias a un modelo `mock` determinista, así que cualquiera puede clonarlo y ejecutarlo al instante (también en CI). Opcionalmente se conecta a la API de OpenAI.

## Qué demuestra

- **Diseño de rúbricas**: cada caso de prueba declara qué checks debe pasar (exactitud, formato, concisión, seguridad).
- **Evaluadores reutilizables**: contención de keywords, JSON válido, longitud máxima, detección de rechazo ante pedidos inseguros, regex.
- **Iteración de prompts**: ver [`prompts/resumen.md`](prompts/resumen.md) para un ejemplo de cómo evoluciona un prompt de v1 a v3.
- **Reproducibilidad**: reporte en consola y en JSON, con puntaje por caso y global.
- **Testing**: suite de `pytest` para los evaluadores.

## Instalación

```bash
pip install -r requirements.txt
```

## Uso

```bash
# Evalúa el modelo mock (sin API key)
python run_eval.py

# Guarda además el reporte en JSON
python run_eval.py --json reporte.json

# Evalúa un modelo real de OpenAI (requiere OPENAI_API_KEY y `pip install openai`)
python run_eval.py --model openai
```

Salida de ejemplo:

```
Scorecard — modelo: mock
============================================================
[1.00]  qa_capital         (exactitud)
         - PASS  contains_all: contiene todas las claves
         - PASS  max_length: 31 chars (límite 60)
...
Puntaje global: 100.0%
```

## Estructura

```
ai-prompt-evals/
├── run_eval.py            # CLI: corre la suite e imprime el scorecard
├── evals/
│   ├── models.py          # MockModel + OpenAIModel (interfaz común)
│   ├── evaluators.py      # checks reutilizables que puntúan respuestas
│   ├── dataset.py         # casos de prueba (la rúbrica)
│   └── runner.py          # ejecuta los casos y arma el reporte
├── prompts/               # versionado e iteración de prompts
└── tests/                 # pytest
```

## Cómo agregar un caso

En `evals/dataset.py`:

```python
TestCase(
    id="mi_caso",
    prompt="Tu instrucción para el modelo.",
    category="exactitud",
    checks=[contains_all(["palabra esperada"]), max_length(120)],
)
```

## Stack

- Python 3.9+
- pytest (dev)
- openai (opcional)

## Licencia

[MIT](LICENSE)
