from dataclasses import dataclass


@dataclass(frozen=True)
class Question:
    """A multiple-choice study question."""

    id: str
    topic: str
    prompt: str
    choices: tuple[str, ...]
    answer: str
    explanation: str

    def __post_init__(self) -> None:
        if not self.topic.strip():
            raise ValueError("topic cannot be blank")
        if not self.prompt.strip():
            raise ValueError("prompt cannot be blank")
        if not self.answer.strip():
            raise ValueError("answer cannot be blank")
        if not self.explanation.strip():
            raise ValueError("explanation cannot be blank")
        if not self.choices:
            raise ValueError("a question must have at least one choice")
        choice_keys = {choice.strip().split(")", 1)[0].upper() for choice in self.choices}
        if self.answer.strip().upper() not in choice_keys:
            raise ValueError("answer must match one of the choices")

