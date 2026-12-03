# Developer note

- Built a standard-library Python CLI around focused OOP components: `Question`, `QuestionSource`/`QuestionBank`, `AnswerEvaluator`, `ProgressTracker`, and `SessionController`.
- Added eight built-in questions covering stacks, queues, linked lists, and Big-O. The bank supports topic filtering and seeded sampling for reproducible sessions.
- Added pytest coverage for answer normalization, question selection, and session progress.
- Incorporated evaluator feedback with required-field validation, invalid-choice handling, weak-topic recommendations, and failure-case tests.
- Expanded the study bank to 20 questions—five per topic—and added seeded randomization for both question order and answer-choice order.
- Added optional adaptive review mode that creates a follow-up set focused on topics missed in the first set.
- Run from this directory with `python main.py --topic all --count 4`; run tests with `python -m pytest`.
