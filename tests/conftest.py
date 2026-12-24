import pytest_asyncio
from httpx import ASGITransport, AsyncClient

from atena_lab.api import create_app
from atena_lab.db import create_engine


@pytest_asyncio.fixture
async def engine():
    """Engine com um SQLite em memória novo para cada teste."""
    engine = create_engine("sqlite+aiosqlite://")
    yield engine
    await engine.dispose()


@pytest_asyncio.fixture
async def app():
    return create_app()


@pytest_asyncio.fixture
async def client(app):
    """Cliente HTTP que chama a aplicação direto, sem abrir porta."""
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        yield client
