from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import SecretStr

BASE_PATH = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_PATH / ".env"

class Settings(BaseSettings):
    db_host : str
    db_port : int
    db_user : str
    db_pass : SecretStr
    db_name : str
    
    model_config = SettingsConfigDict(
        env_file=ENV_PATH,
        env_file_encoding="utf-8",
        extra="ignore"
    )

    secret_code: str
    algorithm: str

    
    @property
    def DATABASE_URL(self) -> str:
        return(
            f"postgresql+asyncpg://{self.db_user}:{self.db_pass.get_secret_value()}@"
            f"{self.db_host}:{self.db_port}/{self.db_name}"
        )
        
settings = Settings()