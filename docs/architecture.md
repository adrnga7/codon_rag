# Architecture

Codon follows the standard RAG pipeline, split into independent modules so each component can be swapped and tested separately.

## Pipeline

```mermaid
flowchart LR
    A["Documents"] --> B["Ingestion<br>parse, clean, chunk"]
    B --> C["Indexing<br>embed, store"]
    C --> D[("ChromaDB")]
    Q["Question"] --> E["Retrieval<br>embed, top-k"]
    D --> E
    E --> F["Generation<br>prompt, LLM, citations"]
    F --> G["Answer + sources"]
    G --> H["Chainlit interface"]
```

## Modules

| Module | Responsibility | Main choices |
|---|---|---|
| `ingestion` | Load documents, extract text, split into chunks | Chunk size and overlap are tuned through experiments |
| `indexing` | Embed chunks, store vectors and metadata | `BAAI/bge-m3`, ChromaDB |
| `retrieval` | Embed the question, return the top-k chunks | Later: hybrid search, reranking |
| `generation` | Build the prompt, call the LLM, cite sources | Ollama, hosted on the school server |
| `app` | Chat interface | Chainlit |

## Principles

- Build a minimal end-to-end pipeline first, then improve one component at a time.
- Keep components interchangeable (embedding model, LLM, vector database).
- Every answer cites its sources; when the documents do not contain the answer, the assistant says so.
- Configuration comes from environment variables (see `.env.example`), never from hard-coded values.
- No sensitive data or secrets in the repository.

## Open questions

- Access rights: whether some documents must be restricted to certain profiles (students, teachers, administrative staff).
- Document formats and parsing quality (native PDFs vs scans, tables).
