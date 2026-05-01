"""共有フィクスチャとカスタムマーカー登録。"""

import pytest
from fastapi.testclient import TestClient

from src.app import app


def pytest_configure(config: pytest.Config) -> None:
    """カスタムマーカーを登録する。"""
    config.addinivalue_line("markers", "spec(spec_id): link test to a specification ID")
    config.addinivalue_line("markers", "unit: unit tests")
    config.addinivalue_line("markers", "integration: integration tests")
    config.addinivalue_line("markers", "e2e: end-to-end tests")


@pytest.fixture
def client() -> TestClient:
    """FastAPI テストクライアント。"""
    return TestClient(app)
