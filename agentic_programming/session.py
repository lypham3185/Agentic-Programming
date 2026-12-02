from collections.abc import Callable, Iterable

from .bank import QuestionSource
from .evaluation import AnswerEvaluator, EvaluationResult
from .models import Question
from .progress import ProgressTracker


class SessionController:
    """Coordinates question selection, evaluation, and progress."""

    def __init__(self, source: QuestionSource, evaluator: AnswerEvaluator | None = None) -> None:
        self.source = source
        self.evaluator = evaluator or AnswerEvaluator()
        self.progress = ProgressTracker()

    def run(self, questions: Iterable[Question], answer_reader: Callable[[Question], str], feedback: Callable[[Question, EvaluationResult], None] | None = None) -> ProgressTracker:
        for question in questions:
            result = self.evaluator.evaluate(question, answer_reader(question))
            self.progress.record(question.topic, result.correct)
            if feedback:
                feedback(question, result)
        return self.progress

