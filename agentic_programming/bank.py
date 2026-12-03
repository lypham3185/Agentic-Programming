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
        selected = available[:count]
        randomized: list[Question] = []
        for question in selected:
            choices = list(question.choices)
            correct_text = next(choice.split(")", 1)[1].strip() for choice in choices
                                     if choice.split(")", 1)[0].strip().upper() == question.answer.strip().upper())
            rng.shuffle(choices)
            letters = "ABCD"
            relabeled = tuple(f"{letters[index]}) {choice.split(')', 1)[1].strip()}" for index, choice in enumerate(choices))
            new_answer = letters[next(index for index, choice in enumerate(relabeled)
                                      if choice.split(')', 1)[1].strip() == correct_text)]
            randomized.append(Question(question.id, question.topic, question.prompt, relabeled,
                                       new_answer, question.explanation))
        return randomized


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
        Question("stack-3", "stacks", "Which stack operation removes the top item?", ("A) push", "B) peek", "C) pop", "D) enqueue"), "C", "Pop removes and returns the item at the top of a stack."),
        Question("stack-4", "stacks", "What does peek do on a stack?", ("A) removes every item", "B) views the top item", "C) sorts the stack", "D) adds to the bottom"), "B", "Peek examines the top item without removing it."),
        Question("queue-3", "queues", "Which principle does a standard queue follow?", ("A) LIFO", "B) FIFO", "C) random order", "D) priority only"), "B", "A queue is First In, First Out."),
        Question("queue-4", "queues", "What is the usual complexity of dequeue with a front pointer?", ("A) O(1)", "B) O(log n)", "C) O(n)", "D) O(n²)"), "A", "Removing from the tracked front is constant time."),
        Question("list-3", "linked lists", "What does the head reference identify?", ("A) last node", "B) first node", "C) middle node", "D) largest node"), "B", "The head points to the first node in the linked list."),
        Question("list-4", "linked lists", "Which linked-list operation may require traversing the list?", ("A) access by index", "B) compare two values", "C) update a known reference", "D) check whether head exists"), "A", "Accessing an index usually requires walking from the head."),
        Question("big-o-3", "big-o", "What is the complexity of scanning every item once?", ("A) O(1)", "B) O(log n)", "C) O(n)", "D) O(n²)"), "C", "One visit per item grows linearly with input size."),
        Question("big-o-4", "big-o", "Which complexity grows fastest for large n?", ("A) O(log n)", "B) O(n)", "C) O(n log n)", "D) O(n²)"), "D", "Quadratic growth eventually exceeds logarithmic, linear, and n-log-n growth."),
        Question("stack-5", "stacks", "Which real-world process is commonly modeled by a stack?", ("A) printer queue", "B) undo history", "C) customer line", "D) network broadcast"), "B", "Undo operations commonly remove the most recent action first."),
        Question("queue-5", "queues", "Which real-world process is commonly modeled by a queue?", ("A) browser back button", "B) function call stack", "C) people waiting in line", "D) nested parentheses"), "C", "People in a line are served in the order they arrive."),
        Question("list-5", "linked lists", "What usually terminates a singly linked list?", ("A) a head loop", "B) a null next reference", "C) a sorted tail", "D) a queue marker"), "B", "The final node normally points to null to mark the end."),
        Question("big-o-5", "big-o", "What is the complexity of reading an array element by index?", ("A) O(1)", "B) O(log n)", "C) O(n)", "D) O(n²)"), "A", "Arrays support direct indexed access in constant time."),
    ])
