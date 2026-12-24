import argparse

import uvicorn

from atena_lab.api import app


def main() -> None:
    parser = argparse.ArgumentParser(description="Servidor local do Atena Lab")
    parser.add_argument("--port", type=int, default=8010)
    args = parser.parse_args()

    uvicorn.run(app, host="127.0.0.1", port=args.port)


if __name__ == "__main__":
    main()
