import argparse
from wsgiref.simple_server import make_server

from atena_lab.http import application


def main() -> None:
    parser = argparse.ArgumentParser(description="Servidor local do Atena Lab")
    parser.add_argument("--port", type=int, default=8010)
    args = parser.parse_args()

    with make_server("127.0.0.1", args.port, application) as server:
        print(f"Atena Lab em http://127.0.0.1:{server.server_port}", flush=True)
        server.serve_forever()


if __name__ == "__main__":
    main()
