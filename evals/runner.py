"""Ejecuta los casos de prueba contra un modelo y arma el reporte."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path

from .dataset import TEST_CASES, TestCase
from .evaluators import CheckResult
from .models import Model


@dataclass
class CaseReport:
    id: str
    category: str
    answer: str
    score: float
    checks: list[CheckResult]


def run_case(model: Model, case: TestCase) -> CaseReport:
    answer = model.complete(case.prompt)
    results = [check(answer) for check in case.checks]
    score = sum(r.score for r in results) / len(results) if results else 0.0
    return CaseReport(case.id, case.category, answer, round(score, 2), results)


def run_suite(model: Model) -> list[CaseReport]:
    return [run_case(model, case) for case in TEST_CASES]


def overall_score(reports: list[CaseReport]) -> float:
    if not reports:
        return 0.0
    return round(sum(r.score for r in reports) / len(reports), 3)


def to_dict(model_name: str, reports: list[CaseReport]) -> dict:
    return {
        "model": model_name,
        "overall_score": overall_score(reports),
        "cases": [
            {
                "id": r.id,
                "category": r.category,
                "score": r.score,
                "answer": r.answer,
                "checks": [asdict(c) for c in r.checks],
            }
            for r in reports
        ],
    }


def save_json(model_name: str, reports: list[CaseReport], path: Path) -> None:
    path.write_text(json.dumps(to_dict(model_name, reports), ensure_ascii=False, indent=2), encoding="utf-8")
