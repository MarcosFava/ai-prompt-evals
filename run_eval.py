"""Punto de entrada: corre la suite de evaluación e imprime un scorecard.

Uso:
    python run_eval.py                 # usa el MockModel (sin API key)
    python run_eval.py --model openai  # usa OpenAI (requiere OPENAI_API_KEY)
    python run_eval.py --json out.json # además guarda el reporte en JSON
"""

from __future__ import annotations

import argparse
from pathlib import Path

from evals.models import MockModel, Model, OpenAIModel
from evals.runner import overall_score, run_suite, save_json

GREEN, YELLOW, RED, RESET = "\033[92m", "\033[93m", "\033[91m", "\033[0m"


def color_for(score: float) -> str:
    if score >= 0.99:
        return GREEN
    if score >= 0.5:
        return YELLOW
    return RED


def build_model(name: str) -> Model:
    if name == "openai":
        return OpenAIModel()
    return MockModel()


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluación de respuestas de LLMs con rúbricas.")
    parser.add_argument("--model", default="mock", choices=["mock", "openai"], help="Modelo a evaluar")
    parser.add_argument("--json", type=Path, default=None, help="Ruta para guardar el reporte en JSON")
    args = parser.parse_args()

    model = build_model(args.model)
    reports = run_suite(model)

    print(f"\nScorecard — modelo: {model.name}\n" + "=" * 60)
    for r in reports:
        c = color_for(r.score)
        print(f"{c}[{r.score:>4.2f}]{RESET}  {r.id:<18} ({r.category})")
        for check in r.checks:
            mark = "PASS" if check.score >= 0.99 else "FAIL"
            print(f"         - {mark}  {check.name}: {check.detail}")

    total = overall_score(reports)
    print("=" * 60)
    print(f"{color_for(total)}Puntaje global: {total:.1%}{RESET}\n")

    if args.json:
        save_json(model.name, reports, args.json)
        print(f"Reporte guardado en: {args.json.resolve()}")


if __name__ == "__main__":
    main()
