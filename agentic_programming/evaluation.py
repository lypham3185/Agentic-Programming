from dataclasses import dataclass

from .models import Question


@dataclass(frozen=True)
class EvaluationResult:
    correct: bool
    expected: str
    explanation: str
    valid_input: bool = True


class AnswerEvaluator:
    def evaluate(self, question: Question, answer: str) -> EvaluationResult:
        normalized = answer.strip().upper()
        expected = question.answer.strip().upper()
        valid_keys = {choice.strip().split(")", 1)[0].upper() for choice in question.choices}
        if normalized not in valid_keys:
            return EvaluationResult(False, expected, "Invalid choice. Enter one of: " + ", ".join(sorted(valid_keys)), False)
        return EvaluationResult(normalized == expected, expected, question.explanation)

