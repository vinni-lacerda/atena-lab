import json
from http import HTTPStatus
from wsgiref.types import StartResponse, WSGIEnvironment


def application(environ: WSGIEnvironment, start_response: StartResponse) -> list[bytes]:
    if environ["REQUEST_METHOD"] == "GET" and environ["PATH_INFO"] == "/health":
        status = HTTPStatus.OK
        payload = {"status": "ok"}
    else:
        status = HTTPStatus.NOT_FOUND
        payload = {"erro": "rota_nao_encontrada"}

    body = json.dumps(payload).encode("utf-8")
    headers = [
        ("Content-Type", "application/json"),
        ("Content-Length", str(len(body))),
    ]
    start_response(f"{status.value} {status.phrase}", headers)
    return [body]
