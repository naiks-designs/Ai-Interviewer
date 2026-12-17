from __future__ import annotations

from collections import defaultdict

from ai_interviewer.config import SCORE_WEIGHTS


def calculate_category_scores(evaluations: list) -> dict[str, float]:
    totals: defaultdict[str, list[int]] = defaultdict(list)
    for evaluation in evaluations:
        for dimension, score in evaluation.scores.items():
            totals[dimension].append(score)
    if not evaluations:
        return {dimension: 0.0 for dimension in SCORE_WEIGHTS}
    return {
        dimension: round(sum(totals[dimension]) / len(totals[dimension]) * 20, 1)
        for dimension in SCORE_WEIGHTS
    }


def calculate_overall_score(evaluations: list) -> int:
    if not evaluations:
        return 0
    weighted = 0.0
    for dimension, weight in SCORE_WEIGHTS.items():
        scores = [evaluation.scores[dimension] for evaluation in evaluations]
        average = sum(scores) / len(scores)
        weighted += (average / 5.0) * 100.0 * weight
    return round(weighted)
