# Contributing to Codon

## Workflow

1. Pick a task in the Notion **Tasks** database and assign it to yourself.
2. Create a branch from `main`:
   - `feat/<short-name>` for new functionality
   - `fix/<short-name>` for bug fixes
   - `docs/<short-name>` for documentation
   - `exp/<short-name>` for experiments (chunking, embeddings, prompts...)
3. Make small, focused commits with clear messages, for example `feat: add PDF loader` or `fix: handle empty pages`.
4. Open a pull request using the template and link the Notion task. At least one teammate reviews it before merging.
5. Delete the branch after merging.

## Experiments

Any change that affects retrieval or generation quality (chunk size, embedding model, prompt, top-k...) is logged in the Notion **Experiments & evaluation** database with its parameters and results. Change one variable at a time.

## Decisions

Structuring choices (tools, models, architecture) go through the Notion **Decisions** database before being merged.

## Code quality

Before opening a pull request:

```bash
ruff check .
pytest
```

## Never commit

- `.env` files, API keys or tokens
- Institutional documents or anything derived from them (`data/`, vector store files)
- Personal data of students, teachers or staff
