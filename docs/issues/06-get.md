# Expor a leitura por número CNJ

**Ordem 06 · Depois de Ordenar fontes para a consulta**

Implemente `GET /api/v2/processos/numero_cnj/{numero}` em cima das funções anteriores. Declare o JSON de resposta com models do Pydantic e entregue a sessão à rota com `Depends`. Disponibilize a aplicação com um caminho de banco configurável por `ATENA_LAB_DB`, usando `data/atena.sqlite3` como padrão local. Documente como criar e preencher o banco de exemplo para tentar a rota antes da chegada da ingestão.

## Critérios de aceite

- [ ] As duas formas do CNJ retornam `200` e o [JSON de leitura](../contrato.md#leitura) na ordem esperada.
- [ ] Número inválido retorna `400` e número ausente retorna `404`, com os respectivos corpos do contrato.
- [ ] Um processo só com diário retorna `200`, inclui o diário e usa `vara_origem` em `unidade_origem`.
- [ ] Quando a primeira fonte da lista difere do principal gravado, `unidade_origem` vem da capa da primeira fonte.
- [ ] O teste HTTP usa um SQLite descartável e `GET /health` continua passando.

## Teste primeiro

Estenda `tests/test_api.py` com um banco temporário já populado, usando a fixture `client`. Como a requisição de teste encontra o mesmo banco usado para cadastrar a fixture?
