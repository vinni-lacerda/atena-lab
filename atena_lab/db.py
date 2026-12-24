from sqlalchemy import event
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Classe base dos models. `Base.metadata` conhece as tabelas declaradas."""


def create_engine(database_url: str) -> AsyncEngine:
    """Crie o engine assíncrono. Quem chama é responsável por `await engine.dispose()`.

    Exemplos de URL: `sqlite+aiosqlite://` (em memória) e
    `sqlite+aiosqlite:///data/atena.sqlite3` (arquivo).
    """
    engine = create_async_engine(database_url)

    # O SQLite só verifica chaves estrangeiras se cada conexão pedir.
    @event.listens_for(engine.sync_engine, "connect")
    def habilitar_chaves_estrangeiras(dbapi_connection, _connection_record):
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys = ON")
        cursor.close()

    return engine


def create_session_factory(engine: AsyncEngine) -> async_sessionmaker[AsyncSession]:
    """Crie a fábrica de sessões.

    `expire_on_commit=False` permite ler os atributos de um objeto depois do commit
    sem disparar uma nova consulta, o que falharia fora de um `await`.
    """
    return async_sessionmaker(engine, expire_on_commit=False)
