# Development Document: ECE 3310 Data Structures Study Platform

## Purpose

This application helps students prepare for ECE 3310 Data Structures through short multiple-choice quizzes on stacks, queues, linked lists, and Big-O analysis. It is inspired by the topic organization of [NeetCode](https://neetcode.io/roadmap).

## GitHub repository

[Agentic-Programming on GitHub](https://github.com/lypham3185/Agentic-Programming)

## Project scope and learning objectives

The first milestone deliberately limits the platform to a console application and four foundational topics. It now includes 20 built-in questions—five per topic—plus seeded question ordering and randomized answer-choice ordering while preserving the correct answer. This keeps the project achievable for the progress demo while leaving clear extension points for visual explanations and additional ECE 3310 topics.

By completing a session, a learner should be able to identify a data structure's defining behavior, recognize common operations, and connect a simple operation to its asymptotic complexity.

## Design

The CLI accepts a topic, question count, and optional random seed. It displays each question, validates the answer choice, evaluates the response, explains the result, and reports score plus review recommendations.

Failure conditions are handled by rejecting blank required question fields, returning an empty selection for invalid counts, reporting unknown topics, and reprompting for malformed answer choices. Scores remain between 0% and 100%.

### OOP structure

- `Question`: immutable question data and validation.
- `QuestionSource`: small interface for question providers.
- `QuestionBank`: topic filtering and deterministic sampling.
- `AnswerEvaluator`: answer comparison and feedback.
- `ProgressTracker`: score and weak-topic recommendations.
- `SessionController`: coordinates a quiz session.
- `main.py`: console wiring and user interaction.

This applies SRP by keeping data, retrieval, evaluation, progress, and orchestration separate. It applies ISP through the focused `QuestionSource` interface, allowing another provider to replace the in-memory bank.

### Design decisions and alternatives

The platform uses multiple-choice questions in the first release because answer evaluation is deterministic and easy to test. A free-response system would provide richer practice but would require a more complex grading policy and could make correctness difficult to validate. The `QuestionSource` interface keeps that future change isolated: a file-backed or API-backed source can be added without rewriting the session controller.

The console interface is also intentional. It demonstrates the domain model without making the lab dependent on a web framework. A graphical interface can be added later as another client of the same application classes.

Each run accepts an optional `--seed` so a demo can be reproducible while still producing a different randomized session when the seed changes.

The optional `--adaptive-review` mode adds a follow-up set focused on topics answered incorrectly in the first set. It selects new questions from those topics when available and falls back to missed questions if the topic has no unused questions.

## Agent pipeline

1. **Developer** implements a feature and records changes in `AGENT_LOG.md`.
2. **Evaluator** compares the implementation to this document and writes `AGENT_EVALUATION.md`.
3. **Tester** runs or statically verifies tests and writes `TEST_REPORT.md`.
4. The student reviews the reports, decides whether revisions are needed, and repeats the cycle.

### Evidence produced by the pipeline

- `AGENT_LOG.md` records the Developer's implementation milestone.
- `AGENT_EVALUATION.md` records the Evaluator's initial findings and follow-up approval.
- `TEST_REPORT.md` records the runtime environment and the final result of 10 passing tests.
- `images/demo-successful-run.png` records a live four-question session with a 4/4 score.

These artifacts make the programmer-in-the-loop decisions reviewable instead of treating the agent output as an unverified answer.

## Validation

The test suite covers answer normalization, invalid answers, required-field validation, deterministic sampling, correct and incorrect scoring, weak-topic recommendations, and empty selections.

Run from this folder after installing Python 3.10+ and pytest:

```powershell
python main.py --topic all --count 4 --seed 7
python -m pytest
```

The included `.vscode/settings.json` selects the installed Python interpreter and configures pytest for VS Code.

## MCP and OOP connection

OOP objects expose focused interfaces while hiding implementation details. MCP similarly standardizes how a client interacts with tools and resources without depending on their internal implementations. `QuestionSource` demonstrates this same boundary: the session can use an in-memory, file-based, or remote source through one small interface.

## Demo evidence

Add screenshots or a GIF to `images/` showing topic selection, quiz feedback, the final score, and test results. The current environment did not have Python installed, so runtime screenshots must be captured after running the project on a machine with Python.

The project now includes `images/demo-editor-terminal.png` and `images/demo-successful-run.png` as evidence of the VS Code setup and successful 4/4 application run. Add a test-results screenshot after running `python -m pytest` if your instructor requires one.
