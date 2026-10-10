from codon.config import Settings


def test_default_settings():
    settings = Settings(_env_file=None)
    assert settings.embedding_model == "BAAI/bge-m3"
    assert settings.chunk_overlap < settings.chunk_size
    assert settings.top_k > 0
