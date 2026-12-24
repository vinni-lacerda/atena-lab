import pytest
from fastapi import HTTPException
from pydantic import BaseModel


class EntradaDeTeste(BaseModel):
    numero: int


async def test_health(client):
    response = await client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


async def test_rota_desconhecida(client):
    response = await client.get("/outra-rota")

    assert response.status_code == 404
    assert response.json() == {"erro": "rota_nao_encontrada"}


async def test_metodo_nao_permitido(client):
    response = await client.post("/health")

    assert response.status_code == 405
    assert response.json() == {"erro": "metodo_nao_permitido"}


async def test_erro_levantado_por_uma_rota_usa_o_formato_do_contrato(app, client):
    @app.get("/rota-de-teste")
    async def rota_de_teste():
        raise HTTPException(status_code=404, detail="algum_codigo")

    response = await client.get("/rota-de-teste")

    assert response.status_code == 404
    assert response.json() == {"erro": "algum_codigo"}


@pytest.mark.parametrize("corpo", ["{", "{}", '{"numero": "abc"}'])
async def test_entrada_invalida_retorna_400(app, client, corpo):
    @app.post("/rota-de-teste")
    async def rota_de_teste(entrada: EntradaDeTeste):
        return entrada

    response = await client.post(
        "/rota-de-teste", content=corpo, headers={"Content-Type": "application/json"}
    )

    assert response.status_code == 400
    assert response.json() == {"erro": "entrada_invalida"}
