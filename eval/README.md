# Evaluation

This folder holds the reference question set and the evaluation scripts.

## Reference question set

Questions are collected from students, teachers and administrative staff through the anonymous form, then selected and completed by the team. Suggested columns for `questions.csv`:

| Column | Description |
|---|---|
| `id` | Unique identifier |
| `question` | The question, as asked |
| `language` | `fr` or `en` |
| `profile` | `student`, `teacher` or `administrative` |
| `topic` | Topic of the question |
| `expected_answer` | Reference answer, written by the team |
| `source_document` | Document containing the answer |
| `source_passage` | Page or section |
| `answerable` | `yes` if the documents contain the answer, `no` otherwise (the assistant should then say it does not know) |

Do not include personal data in this file.

## What we measure

- **Retrieval**: is the right passage in the top-k results? (recall@k)
- **Generation**: is the answer faithful to the retrieved passages and does it answer the question?
- **Abstention**: does the assistant say "I don't know" on unanswerable questions?

Every evaluation run is logged in the Notion **Experiments & evaluation** database.
