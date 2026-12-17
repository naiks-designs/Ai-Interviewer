from ai_interviewer.models.evaluation import AnswerEvaluation
from ai_interviewer.utils.scoring import calculate_category_scores, calculate_overall_score


def make_evaluation(scores):
    return AnswerEvaluation(question_id="q1", scores=scores, feedback="Good")


def test_weighted_overall_score():
    scores = {"relevance": 5, "accuracy": 5, "clarity": 5, "examples": 5, "communication": 5}
    assert calculate_overall_score([make_evaluation(scores)]) == 100


def test_category_scores_are_percentage_of_five_point_scale():
    scores = {"relevance": 3, "accuracy": 4, "clarity": 2, "examples": 5, "communication": 1}
    result = calculate_category_scores([make_evaluation(scores)])
    assert result["relevance"] == 60.0
    assert result["accuracy"] == 80.0
