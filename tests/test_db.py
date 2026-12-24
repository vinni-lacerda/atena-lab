from sqlalchemy import text

from atena_lab.db import create_engine, create_session_factory


async def test_conexao_habilita_chaves_estrangeiras(engine):
    async with engine.connect() as connection:
        assert await connection.scalar(text("PRAGMA foreign_keys")) == 1


async def test_toda_conexao_de_um_banco_em_arquivo_habilita_chaves_estrangeiras(tmp_path):
    engine = create_engine(f"sqlite+aiosqlite:///{tmp_path / 'teste.sqlite3'}")
    try:
        async with engine.connect() as primeira, engine.connect() as segunda:
            assert await primeira.scalar(text("PRAGMA foreign_keys")) == 1
            assert await segunda.scalar(text("PRAGMA foreign_keys")) == 1
    finally:
        await engine.dispose()


async def test_sessoes_do_mesmo_engine_enxergam_o_mesmo_banco_em_memoria(engine):
    session_factory = create_session_factory(engine)

    async with session_factory() as session, session.begin():
        await session.execute(text("CREATE TABLE exemplo (id INTEGER PRIMARY KEY)"))
        await session.execute(text("INSERT INTO exemplo (id) VALUES (7)"))

    async with session_factory() as session:
        assert await session.scalar(text("SELECT id FROM exemplo")) == 7
