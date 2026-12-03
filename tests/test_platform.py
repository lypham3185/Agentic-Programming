from agentic_programming.bank import QuestionBank, sample_questions
from agentic_programming.evaluation import AnswerEvaluator
from agentic_programming.models import Question
from agentic_programming.session import SessionController
import pytest


def test_evaluator_is_case_and_whitespace_insensitive():
    question = Question("q", "stacks", "Pick A", ("A", "B"), "A", "because")
    result = AnswerEvaluator().evaluate(question, " a ")
    assert result.correct


def test_invalid_answer_is_safe_and_explains_valid_choices():
    question = Question("q", "stacks", "Pick A", ("A", "B"), "A", "because")
    result = AnswerEvaluator().evaluate(question, "")
    assert not result.correct
    assert not result.valid_input
    assert "Invalid choice" in result.explanation


@pytest.mark.parametrize("field", ["topic", "prompt", "answer", "explanation"])
def test_question_rejects_blank_required_fields(field):
    values = dict(id="q", topic="topic", prompt="prompt", choices=("A",), answer="A", explanation="why")
    values[field] = ""
    with pytest.raises(ValueError):
        Question(**values)


def test_bank_filters_and_samples_deterministically():
    bank = sample_questions()
    assert len(bank.questions()) == 20
    assert len(bank.questions("queues")) == 5
    assert [q.id for q in bank.sample(3, seed=7)] == [q.id for q in bank.sample(3, seed=7)]


def test_randomized_choices_keep_the_correct_answer_valid():
    bank = sample_questions()
    for question in bank.sample(12, seed=11):
        assert any(choice.startswith(question.answer + ")") for choice in question.choices)


def test_session_records_progress():
    bank = QuestionBank([Question("q", "big-o", "Pick A", ("A", "B"), "A", "because")])
    session = SessionController(bank)
    progress = session.run(bank.questions(), lambda _: "B")
    assert progress.attempted == 1
    assert progress.correct == 0
    assert progress.accuracy == 0


def test_correct_answer_increases_score_and_recommends_weak_topic():
    bank = QuestionBank([
        Question("q1", "stacks", "Pick A", ("A", "B"), "A", "because"),
        Question("q2", "queues", "Pick A", ("A", "B"), "A", "because"),
    ])
    session = SessionController(bank)
    progress = session.run(bank.questions(), lambda question: "A" if question.topic == "stacks" else "B")
    assert progress.correct == 1
    assert progress.accuracy == 0.5
    assert progress.weak_topics() == ["queues"]
    assert "Review recommendations: queues" in progress.summary()


def test_empty_question_selection_is_safe():
    assert sample_questions().sample(0) == []
