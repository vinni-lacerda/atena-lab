# Atena Lab

Projeto de estudo em Python, FastAPI e SQLAlchemy assíncrono sobre o fluxo de ingestão e leitura de processos judiciais. Você vai receber dados fictícios de um provedor, persistir as fontes de um processo, escolher a fonte principal e expor uma consulta por número CNJ.

A base inclui a aplicação FastAPI com `GET /health`, o formato dos erros HTTP, o engine e a fábrica de sessões do SQLAlchemy e testes da infraestrutura. As tabelas, as regras e as rotas de negócio fazem parte dos exercícios.

## Ferramentas

| Biblioteca | Papel no laboratório |
| --- | --- |
| `fastapi` e `uvicorn` | Rotas HTTP e servidor local |
| `pydantic` | Validação do corpo do POST e formato do JSON de resposta |
| `sqlalchemy` (assíncrono) e `aiosqlite` | Models, consultas e transações em SQLite |
| `pytest`, `pytest-asyncio` e `httpx` | Testes assíncronos e cliente HTTP dos testes |

O número CNJ é interpretado com expressão regular, sem biblioteca externa.

## Rodar localmente

Use Python 3.11 ou 3.12. No Ubuntu, o módulo `venv` vem no pacote `python3-venv`.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

Se preferir Poetry 2, use `poetry install --extras dev` e coloque `poetry run` antes dos comandos abaixo.

```bash
python -m pytest -v
python -m atena_lab
```

Em outro terminal, consulte o servidor.

```bash
curl -i http://127.0.0.1:8010/health
```

A resposta esperada tem status `200` e corpo `{"status": "ok"}`. Se a porta estiver ocupada, use `python -m atena_lab --port 8011` e ajuste a URL. A documentação interativa das rotas fica em `http://127.0.0.1:8010/docs`.

## Trilha de issues

Siga a ordem da tabela. Em cada exercício, escreva um teste para o primeiro critério de aceite, veja-o falhar, implemente o comportamento e rode a suíte inteira antes de avançar. Use a [descrição do fluxo e os exemplos esperados](docs/contrato.md) para decidir quais casos cobrir.

| Ordem | Exercício | Você entrega |
| --- | --- | --- |
| 01 | [Criar o schema SQLite](docs/issues/01-schema.md) | Models, chaves e inicialização do banco |
| 02 | [Normalizar CNJ e localizar o processo](docs/issues/02-cnj.md) | Busca por CNJ formatado ou compacto |
| 03 | [Consultar fontes e capas de um processo](docs/issues/03-fontes.md) | Consulta relacional dos vínculos |
| 04 | [Escolher e persistir a fonte principal](docs/issues/04-principal.md) | Seleção e desempates da ingestão |
| 05 | [Ordenar fontes para a consulta](docs/issues/05-ordenacao.md) | Lista de fontes ativas para a API |
| 06 | [Expor a leitura por número CNJ](docs/issues/06-get.md) | Rota de leitura com testes HTTP |
| 07 | [Sincronizar dados de um provedor fictício](docs/issues/07-sincronizacao.md) | Importação em transação e reexecução segura |
| 08 | [Expor a ingestão e testar o fluxo completo](docs/issues/08-post.md) | Rota de ingestão e validação HTTP de ponta a ponta |

O fluxo completo termina quando um `POST /atualizar_processo` importa o processo fictício e um `GET /api/v2/processos/numero_cnj/{numero}` retorna suas fontes na ordem esperada.
