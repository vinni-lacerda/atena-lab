# Criar o schema SQLite

**Ordem 01 · Sem dependências**

Crie o schema que permita guardar um processo com fontes de tribunal e de diário. Declare os models do SQLAlchemy a partir da classe `Base` de `atena_lab/db.py`, com `Mapped` e `mapped_column`. Defina uma função assíncrona que receba o engine e crie as tabelas, e use-a também nos testes seguintes. `Base.metadata.create_all` é síncrono, então procure como executá-lo com `run_sync`.

## Critérios de aceite

- [ ] É possível inicializar um banco vazio e inicializá-lo de novo preservando os registros existentes.
- [ ] O banco contém `tribunal`, `processo`, `fonte`, `processo_fonte` e `capa`, com as chaves e os campos do [contrato](../contrato.md#dados).
- [ ] O SQLite rejeita CNJ repetido, fonte com identidade repetida, vínculo duplicado e segunda capa no mesmo vínculo.
- [ ] O SQLite rejeita referências a IDs inexistentes, tipos de fonte fora de `TRIBUNAL` e `DIARIO_OFICIAL` e graus fora de 1 a 3.
- [ ] É possível cadastrar um processo com principal nulo, criar seu vínculo e então gravar esse vínculo como principal.

## Teste primeiro

Com a fixture `engine`, que entrega um SQLite em memória, cadastre um processo com dois vínculos e uma capa. Depois tente repetir o CNJ e inserir um vínculo com uma fonte inexistente. Os dois casos levantam `IntegrityError`. Como diferenciar um erro de unicidade de um erro de integridade referencial ao depurar?
