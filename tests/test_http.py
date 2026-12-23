import json
import unittest
from wsgiref.util import setup_testing_defaults

from atena_lab.http import application


class HTTPTest(unittest.TestCase):
    def request(self, path, method="GET"):
        environ = {"PATH_INFO": path, "REQUEST_METHOD": method}
        setup_testing_defaults(environ)
        response = {}

        def start_response(status, headers):
            response["status"] = status
            response["headers"] = dict(headers)

        body = b"".join(application(environ, start_response))
        self.assertEqual(response["headers"]["Content-Type"], "application/json")
        self.assertEqual(int(response["headers"]["Content-Length"]), len(body))
        return response["status"], json.loads(body)

    def test_health(self):
        self.assertEqual(self.request("/health"), ("200 OK", {"status": "ok"}))

    def test_rota_desconhecida(self):
        self.assertEqual(
            self.request("/outra-rota"),
            ("404 Not Found", {"erro": "rota_nao_encontrada"}),
        )
