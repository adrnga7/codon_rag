# Codon

**Codon** is a Retrieval-Augmented Generation (RAG) assistant that answers questions from a school's institutional documents (academic regulations, student regulations, quality charters), with precise answers and cited sources.

> In biology, a *codon* is the unit that gets "read" to produce something. Codon does the same with documents: it reads them to produce an answer.

**Status:** early stage, project scoping and repository setup. The pipeline is not implemented yet.

## Who is it for?

Students, teachers and administrative staff, to support academic advising, student orientation, tutoring and administrative decision-making.

## Goals

- Answer questions in natural language, in French and English, from official school documents
- Always cite the source documents and passages used
- Say "I don't know" when the information is not in the documents, instead of inventing an answer
- Measure answer quality on a reference question set built with the school community
- Run with open-source components, with the language model hosted on the school's own server

## How it works

```mermaid
flowchart LR
    A["Documents"] --> B["Parsing and cleaning"]
    B --> C["Chunking"]
    C --> D["Embedding"]
    D --> E[("Vector database")]
    Q["Question"] --> F["Question embedding"]
    F --> G["Top-k retrieval"]
    E --> G
    G --> H["Prompt = instructions + chunks + question"]
    H --> I["LLM"]
    I --> J["Answer + sources"]
```

1. **Ingestion**: load documents, extract text, split into chunks.
2. **Indexing**: embed chunks and store them with metadata (document, page, section).
3. **Retrieval**: embed the question with the same model and fetch the closest chunks.
4. **Generation**: build a prompt from the retrieved chunks and ask the LLM to answer with citations.

See [`docs/architecture.md`](docs/architecture.md) for details.

## Tech stack

| Component | Choice |
|---|---|
| Orchestration | LlamaIndex |
| Vector database | ChromaDB |
| Embeddings | `BAAI/bge-m3` |
| LLM | Ollama (local, hosted on the school server) |
| Interface | Chainlit |

Technical decisions are tracked in the team's Notion workspace and summarised in [`docs/decisions.md`](docs/decisions.md).

## Repository structure

```
codon/
├── src/codon/
│   ├── ingestion/      # loading, parsing, chunking
│   ├── indexing/       # embeddings, vector database
│   ├── retrieval/      # search, reranking
│   ├── generation/     # prompt, LLM, citations
│   ├── app/            # Chainlit interface
│   └── config.py       # settings loaded from environment variables
├── eval/               # reference questions and evaluation scripts
├── notebooks/          # exploration
├── data/
│   ├── raw/            # source documents (never committed)
│   └── processed/      # derived data (never committed)
├── docs/               # architecture and decisions
├── tests/
├── .env.example
└── pyproject.toml
```

## Getting started

### Prerequisites

- Python 3.10 or newer
- [Ollama](https://ollama.com) installed and running, or access to the school's Ollama server
- Git

### Installation

```bash
git clone <repository-url>
cd codon

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -e ".[rag,dev]"

cp .env.example .env             # then edit .env
```

Set `OLLAMA_BASE_URL` and `OLLAMA_MODEL` in `.env`. If you use a local Ollama instance, pull the model first with `ollama pull <model-name>`.

### Checks

```bash
ruff check .
pytest
```

### Data

Place source documents in `data/raw/`. This folder is ignored by Git: institutional documents may contain personal or sensitive data and must never be committed.

## Evaluation

Quality is measured on a reference question set (question, expected answer, source passage) collected from students, teachers and administrative staff. See [`eval/README.md`](eval/README.md).

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Project management

Planning, tasks, decisions and experiment logs live in the team's Notion workspace (team access only).

## License

To be decided by the team and the school.
