from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', extra='ignore', case_sensitive=False)

    # AWS is retained only for S3 document storage and AWS deployment/ECR.
    aws_region: str = 'us-east-1'
    aws_access_key_id: str = ''
    aws_secret_access_key: str = ''
    aws_session_token: str = ''
    s3_bucket: str = ''
    database_url: str = ''

    # Select: gemini or openrouter. Never put API keys in source code.
    llm_provider: str = 'gemini'
    gemini_api_key: str = ''
    gemini_model: str = 'gemini-3.5-flash-lite'
    openrouter_api_key: str = ''
    openrouter_model: str = 'openrouter/free'
    llm_max_output_tokens: int = 750
    llm_temperature: float = 0.1

    # Embeddings run locally through FastEmbed; no embedding API key is needed.
    embedding_model: str = 'BAAI/bge-small-en-v1.5'
    embed_dim: int = 384

    max_upload_bytes: int = 10485760
    pinecone_api_key: str = ''
    pinecone_index_name: str = 'atlas-enterprise-ai-free-384'
    pinecone_cloud: str = 'aws'
    pinecone_region: str = 'us-east-1'
    pinecone_ready_timeout: int = 180
    min_relevance: float = 0.25
    hitl_enabled: bool = True
    memory_turns: int = 6


@lru_cache
def settings() -> Settings:
    return Settings()
