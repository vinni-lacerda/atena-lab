# Criar o schema SQLite

**Ordem 01 · Sem dependências**

Crie o schema que permita guardar um processo com fontes de tribunal e de diário. Comece com a conexão em `atena_lab/db.py`. Defina um ponto de entrada para aplicar o schema a uma conexão nova e use-o também nos testes seguintes.

## Critérios de aceite

- [ ] É possível inicializar um banco vazio e inicializá-lo de novo preservando os registros existentes.
- [ ] O banco contém `tribunal`, `processo`, `fonte`, `processo_fonte` e `capa`, com as chaves e os campos do [contrato](../contrato.md#dados).
- [ ] O SQLite rejeita CNJ repetido, fonte com identidade repetida, vínculo duplicado e segunda capa no mesmo vínculo.
- [ ] O SQLite rejeita referências a IDs inexistentes, tipos de fonte fora de `TRIBUNAL` e `DIARIO_OFICIAL` e graus fora de 1 a 3.
- [ ] É possível cadastrar um processo com principal nulo, criar seu vínculo e então gravar esse vínculo como principal.

## Teste primeiro

Em SQLite em memória, cadastre um processo com dois vínculos e uma capa. Depois tente repetir o CNJ e inserir um vínculo com uma fonte inexistente. Como diferenciar um erro de unicidade de um erro de integridade referencial ao depurar?
