"""アプリケーション設定管理。"""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """アプリケーション設定。

    環境変数または .env ファイルから読み込む。
    """

    app_env: str = "development"
    app_debug: bool = True
    app_port: int = 8000

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()
