import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

_ENV_FILE = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(dotenv_path=_ENV_FILE)


@dataclass(frozen=True)
class Settings:
    mysql_host: str
    mysql_port: int
    mysql_user: str
    mysql_password: str
    mysql_database: str

    @classmethod
    def from_env(cls) -> "Settings":
        required = ("MYSQL_USER", "MYSQL_DATABASE")
        missing = [name for name in required if not os.getenv(name)]
        if missing:
            names = ", ".join(missing)
            raise ValueError(f"Missing required environment variable(s): {names}")

        try:
            port = int(os.getenv("MYSQL_PORT", "3306"))
        except ValueError as error:
            raise ValueError("MYSQL_PORT must be an integer") from error

        return cls(
            mysql_host=os.getenv("MYSQL_HOST", "localhost"),
            mysql_port=port,
            mysql_user=os.environ["MYSQL_USER"],
            mysql_password=os.getenv("MYSQL_PASSWORD", ""),
            mysql_database=os.environ["MYSQL_DATABASE"],
        )