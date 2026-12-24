from http import HTTPStatus

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException

# Erros que o próprio framework gera, sem passar por uma rota do laboratório.
ERROS_DO_FRAMEWORK = {
    HTTPStatus.NOT_FOUND: "rota_nao_encontrada",
    HTTPStatus.METHOD_NOT_ALLOWED: "metodo_nao_permitido",
}


async def responder_erro_http(_request: Request, exc: HTTPException) -> JSONResponse:
    """Converta `HTTPException(404, "algum_codigo")` em `{"erro": "algum_codigo"}`."""
    erro = exc.detail
    if erro == HTTPStatus(exc.status_code).phrase:
        erro = ERROS_DO_FRAMEWORK.get(exc.status_code, erro)
    return JSONResponse({"erro": erro}, status_code=exc.status_code, headers=exc.headers)


async def responder_entrada_invalida(
    _request: Request, _exc: RequestValidationError
) -> JSONResponse:
    """O FastAPI responderia 422. O contrato do laboratório pede 400."""
    return JSONResponse({"erro": "entrada_invalida"}, status_code=HTTPStatus.BAD_REQUEST)


def create_app() -> FastAPI:
    app = FastAPI(title="Atena Lab")
    app.add_exception_handler(HTTPException, responder_erro_http)
    app.add_exception_handler(RequestValidationError, responder_entrada_invalida)

    @app.get("/health")
    async def health() -> dict[str, str]:
        return {"status": "ok"}

    return app


app = create_app()
