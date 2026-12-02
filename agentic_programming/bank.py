from abc import ABC, abstractmethod
from collections.abc import Iterable
import random

from .models import Question


class QuestionSource(ABC):
    """Source of questions, allowing the bank to be replaced in tests or apps."""

    @abstractmethod
    def questions(self, topic: str | None = None) -> list[Question]:
        raise NotImplementedError


class QuestionBank(QuestionSource):
    def __init__(self, questions: Iterable[Question] = ()) -> None:
        self._questions = list(questions)

    def questions(self, topic: str | None = None) -> list[Question]:
        if topic is None or topic.lower() == "all":
            return list(self._questions)
        normalized = topic.strip().lower()
        return [q for q in self._questions if q.topic.lower() == normalized]

    def topics(self) -> list[str]:
        return sorted({question.topic for question in self._questions})

    def sample(self, count: int, topic: str | None = None, seed: int | None = None) -> list[Question]:
        available = self.questions(topic)
        if count < 1:
            return []
        rng = random.Random(seed)
        rng.shuffle(available)
        return available[:count]


def sample_questions() -> QuestionBank:
    """Return the built-in study set."""
    return QuestionBank([
        Question("stack-1", "stacks", "Which principle does a stack follow?", ("A) FIFO", "B) LIFO", "C) Random access", "D) Priority order"), "B", "The most recently pushed item is popped first (Last In, First Out)."),
        Question("stack-2", "stacks", "What is the usual time complexity of push on an array-backed stack?", ("A) O(1)", "B) O(log n)", "C) O(n)", "D) O(n²)"), "A", "Push adds at the end, so it is constant time when capacity is available."),
        Question("queue-1", "queues", "Which operation removes an item from a queue?", ("A) enqueue", "B) append", "C) dequeue", "D) push"), "C", "Dequeue removes the item at the front of a queue."),
        Question("queue-2", "queues", "A circular queue is especially useful because it can...", ("A) avoid all memory use", "B) reuse freed positions", "C) sort values automatically", "D) reverse insertion order"), "B", "Circular indexing reuses slots released at the front."),
        Question("list-1", "linked lists", "What does a singly linked-list node normally store?", ("A) only an index", "B) a value and next reference", "C) two sorted arrays", "D) a hash function"), "B", "Each node stores its payload and a reference to the next node."),
        Question("list-2", "linked lists", "With a reference to the node before a target, insertion in a linked list is typically...", ("A) O(1)", "B) O(log n)", "C) O(n)", "D) O(n²)"), "A", "Updating a small number of references is constant time once the position is known."),
        Question("big-o-1", "big-o", "What does Big-O notation describe?", ("A) exact runtime in seconds", "B) asymptotic growth", "C) memory addresses", "D) compiler version"), "B", "Big-O captures how resource use grows as input size increases."),
        Question("big-o-2", "big-o", "What is the complexity of binary search on a sorted array?", ("A) O(1)", "B) O(log n)", "C) O(n)", "D) O(n log n)"), "B", "Each comparison halves the remaining search space."),
    ])
