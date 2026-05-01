.PHONY: help install lint test stubs generate-tests spec-validate verify sdd-status docker-dev docker-test docker-sdd clean

help: ## ヘルプ表示
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## 依存関係インストール
	pip install -e ".[dev]"

lint: ## リンター実行
	ruff check src/ tests/ scripts/
	mypy src/

test: ## テスト実行
	pytest -v

spec-validate: ## 仕様フォーマット検証
	python scripts/validate_specs.py

stubs: ## 仕様からスタブ生成
	python scripts/generate_stubs.py

generate-tests: ## 仕様からテストスケルトン生成
	python scripts/generate_tests.py

verify: ## 仕様⇔コード追跡性検証
	python scripts/verify_traceability.py

sdd-status: ## SDD進捗ダッシュボード
	python scripts/sdd_status.py

docker-dev: ## Docker開発環境起動
	docker compose up dev

docker-test: ## Dockerテスト実行
	docker compose run --rm test

docker-sdd: ## Docker SDDパイプライン実行
	docker compose run --rm sdd-pipeline

clean: ## キャッシュ等を削除
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name .pytest_cache -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name .mypy_cache -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
