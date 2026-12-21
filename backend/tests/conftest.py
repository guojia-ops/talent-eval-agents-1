import pytest
from sqlalchemy import create_engine, text

from app.config import get_settings


@pytest.fixture(scope="session")
def require_postgres():
    """Skip database integration tests when local PostgreSQL is unavailable."""
    engine = create_engine(
        get_settings().database_url,
        connect_args={"connect_timeout": 1},
    )
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
    except Exception as exc:
        pytest.skip(f"PostgreSQL 不可用，跳过数据库集成测试（{type(exc).__name__}）")
    finally:
        engine.dispose()
