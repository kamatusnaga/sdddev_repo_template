"""アプリケーションエントリーポイント。

# STUB: 仕様に基づいて実装する
"""

from fastapi import FastAPI

from src.api.routes import router
from src.config import settings

app = FastAPI(
    title="SDD Project",
    debug=settings.app_debug,
)

app.include_router(router)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("src.app:app", host="0.0.0.0", port=settings.app_port, reload=settings.app_debug)
