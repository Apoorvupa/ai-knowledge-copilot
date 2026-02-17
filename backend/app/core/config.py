try:
    # Pydantic v2
    from pydantic_settings import BaseSettings, SettingsConfigDict
    
    class Settings(BaseSettings):
        APP_NAME: str = "AI Knowledge Copilot"
        API_V1_PREFIX: str = "/api/v1"
        
        OPENAI_API_KEY: str = ""
        VECTOR_DB_URL: str = "http://localhost:6333"
        
        model_config = SettingsConfigDict(env_file=".env")
except ImportError:
    # Pydantic v1 fallback
    from pydantic_settings import BaseSettings

    
    class Settings(BaseSettings):
        APP_NAME: str = "AI Knowledge Copilot"
        API_V1_PREFIX: str = "/api/v1"
        
        OPENAI_API_KEY: str = ""
        VECTOR_DB_URL: str = "http://localhost:6333"
        
        class Config:
            env_file = ".env"


settings = Settings()
