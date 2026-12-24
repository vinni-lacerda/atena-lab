import pytest_asyncio

from atena_lab.db import create_engine


@pytest_asyncio.fixture
async def engine():
    """Engine com um SQLite em memória novo para cada teste."""
    engine = create_engine("sqlite+aiosqlite://")
    yield engine
    await engine.dispose()
