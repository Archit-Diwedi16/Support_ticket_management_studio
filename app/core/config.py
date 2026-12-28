from pydantic_settings import BaseSettings,SettingsConfigDict

class Settings(BaseSettings):

    APP_NAME:str="Support Ticket Management API"
    APP_VERSION:str="1.0.0"
    ENVIRONMENT:str="development"
    DEBUG:bool=True
    DATABASE_URL:str | None =None


    model_config=SettingsConfigDict(env_file=".env",env_file_encoding="utf-8",case_sensitive=False)

settings=Settings()