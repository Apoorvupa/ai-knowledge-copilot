from pydantic_settings import BaseSettings



class LLMSettings(BaseSettings):
    MODEL_NAME: str = "gpt-4o-mini"
    TEMPERATURE: float = 0.3
    MAX_TOKENS: int = 500

    class Config:
        env_file = ".env"


llm_settings = LLMSettings()
