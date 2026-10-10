"""Central configuration, loaded from environment variables and an optional .env file."""

from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    # LLM
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = ""

    # Embeddings
    embedding_model: str = "BAAI/bge-m3"

    # Vector store
    chroma_persist_dir: Path = Path("data/chroma")
    chroma_collection: str = "codon_documents"

    # Data
    raw_data_dir: Path = Path("data/raw")

    # Chunking and retrieval (starting values, to be tuned through experiments)
    chunk_size: int = 512
    chunk_overlap: int = 64
    top_k: int = 5


def get_settings() -> Settings:
    return Settings()
