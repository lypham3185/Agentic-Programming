import argparse

from agentic_programming.bank import sample_questions
from agentic_programming.evaluation import EvaluationResult
from agentic_programming.models import Question
from agentic_programming.session import SessionController


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Study core data structures with short quizzes.")
    parser.add_argument("--topic", default="all", help="stacks, queues, linked lists, big-o, or all")
    parser.add_argument("--count", type=int, default=4, help="number of questions (default: 4)")
    parser.add_argument("--seed", type=int, default=None, help="optional question shuffle seed")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    bank = sample_questions()
    questions = bank.sample(args.count, args.topic, args.seed)
    if not questions:
        print("No questions found. Try --topic all or one of: " + ", ".join(bank.topics()))
        return 2
    print(f"Data Structures Study Platform — {len(questions)} question(s)")
    print("Type the choice letter, or Ctrl+C to quit.\n")

    controller = SessionController(bank)

    def read_answer(question: Question) -> str:
        print(f"[{question.topic}] {question.prompt}")
        print("  " + "\n  ".join(question.choices))
        while True:
            answer = input("Answer: ").strip()
            keys = {choice.split(")", 1)[0].strip().upper() for choice in question.choices}
            if answer.upper() in keys:
                return answer
            print("Invalid choice. Please enter one of: " + ", ".join(sorted(keys)))

    def show_feedback(question: Question, result: EvaluationResult) -> None:
        print(("Correct!" if result.correct else f"Not quite. Correct answer: {result.expected}") + f" {result.explanation}\n")

    try:
        controller.run(questions, read_answer, show_feedback)
    except (KeyboardInterrupt, EOFError):
        print("\nSession ended.")
    print(controller.progress.summary())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
