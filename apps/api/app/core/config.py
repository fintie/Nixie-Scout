from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = 'Nixie Scout API'
    environment: str = 'development'
    database_url: str = 'postgresql+psycopg://postgres:postgres@localhost:5432/nixie_scout'
    redis_url: str = 'redis://localhost:6379/0'
    openai_api_base: str = 'https://api.openai.com/v1'
    openai_api_key: str = ''
    whatsapp_access_token: str = ''
    whatsapp_phone_number_id: str = ''
    whatsapp_verify_token: str = 'nixie-verify-token'

    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8', extra='ignore')


settings = Settings()
