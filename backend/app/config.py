from pydantic_settings import BaseSettings
from typing import Literal


class Settings(BaseSettings):
    PROJECT_NAME: str = "AI 旅行规划助手"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    CORS_ORIGINS: list = [
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ]

    LLM_PROVIDER: Literal["openai", "openai-compatible", "qwen", "wenxin", "doubao", "mock"] = "qwen"

    OPENAI_API_KEY: str = ""
    OPENAI_API_BASE: str = "https://api.openai.com/v1"
    OPENAI_MODEL: str = "gpt-4o-mini"

    QWEN_API_KEY: str = ""
    QWEN_MODEL: str = "qwen-max"

    WENXIN_API_KEY: str = ""
    WENXIN_SECRET_KEY: str = ""
    WENXIN_MODEL: str = "ernie-3.5"

    DOUBAO_API_KEY: str = ""
    DOUBAO_MODEL: str = "doubao-pro-32k"

    LLM_TEMPERATURE: float = 0.7
    LLM_MAX_TOKENS: int = 4000

    ENABLE_FALLBACK: bool = True

    class Config:
        case_sensitive = True
        env_file = ".env"


settings = Settings()
