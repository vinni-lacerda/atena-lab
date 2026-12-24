# Fluxo e contrato do laboratório

O mesmo SQLite é usado pela ingestão e pela leitura, por meio do SQLAlchemy assíncrono. O provedor fictício fornece dados em memória. O ponto de partida é a descrição do fluxo recebida da equipe, com regras explícitas para os casos em que o laboratório precisa de um resultado determinístico.

```mermaid
flowchart LR
    POST["POST /atualizar_processo"] --> S["Sincronizar com provedor fictício"]
    S --> P["Persistir processo, fontes, vínculos e capas"]
    P --> A["Recalcular a fonte principal"]
    A --> DB[(SQLite)]
    GET["GET por CNJ"] --> DB
    DB --> O["Ordenar fontes ativas e montar o JSON"]
```

## Dados

- `tribunal` tem uma sigla única. `processo` tem um `numero_cnj` único, tribunal de origem, `vara_origem` e referência opcional a `processo_fonte_principal_id`.
- `fonte` pertence a um tribunal e tem `nome`, `sigla`, `tipo`, `grau` e `sistema`. A identidade da fonte usa a combinação `tribunal_id, nome, grau, sistema, tipo`.
- `processo_fonte` representa o vínculo entre um processo e uma fonte. Guarda `data_inicio`, `arquivado`, `extra_instancia` e `deleted_at`. No laboratório, cada par processo e fonte tem um vínculo.
- `capa` pertence a um vínculo e tem `assunto_principal_id`, `valor_causa_centavos` e `unidade`. Cada vínculo tem até uma capa. Um inteiro em centavos é a representação escolhida para o valor no SQLite.
- Use datas no formato `AAAA-MM-DD` para `data_inicio`. `deleted_at` preenchido indica exclusão lógica. Vínculos arquivados continuam ativos enquanto `deleted_at` for nulo.

O CNJ entra em formato `NNNNNNN-DD.AAAA.J.TR.OOOO` ou com 20 dígitos ASCII. Guarde o formato com pontuação. Para o exemplo, o segmento `8.26` identifica o TJSP. O laboratório valida o formato com expressão regular. O provedor fornece o sistema da fonte e a vara de origem.

## Fonte principal na ingestão

1. Considere os vínculos do processo cujo tipo seja `TRIBUNAL` e cujo `deleted_at` seja nulo.
2. Priorize o menor grau. No grau 1, priorize uma capa com `assunto_principal_id` preenchido e `valor_causa_centavos > 0`.
3. Use a data de início mais recente no grau 1 e a mais antiga nos demais graus. Uma data nula fica depois das datas conhecidas. No empate final, o laboratório usa o menor ID do vínculo.
4. Persista o ID do vencedor em `processo_fonte_principal_id`, ou `NULL` quando nenhum vínculo for elegível.

## Lista de fontes na leitura

Retorne todos os vínculos ativos. A ordem segue a API de referência e **não é igual à da seleção do principal**.

1. Fontes `TRIBUNAL` aparecem por grau crescente, seguidas por `DIARIO_OFICIAL`.
2. Entre tribunais no grau 1, uma capa completa vence uma incompleta, qualquer que seja a data. Capa completa tem o mesmo significado da seleção do principal.
3. Nos demais empates, use a data de início crescente em todos os graus e também entre diários. Uma data nula fica **antes** das datas conhecidas.
4. No empate final, o laboratório usa o menor ID do vínculo.

| Empate no grau 1 | Principal na ingestão | Lista na leitura |
| --- | --- | --- |
| Capa completa | Vence a data | Vence a data |
| Data de início | Mais recente primeiro | Mais antiga primeiro |
| Data nula | Por último | Primeiro |

Por isso, a primeira fonte da lista pode ser diferente do vínculo gravado em `processo_fonte_principal_id`.

## Erros HTTP

Todo erro responde com um JSON no formato `{"erro": "codigo"}`. A base já faz essa conversão em `atena_lab/api.py`.

- Em uma rota, `raise HTTPException(status_code=404, detail="processo_nao_encontrado")` produz `404` com `{"erro": "processo_nao_encontrado"}`.
- Quando a validação do FastAPI ou do Pydantic falha, a resposta é `400` com `{"erro": "entrada_invalida"}`. O padrão do FastAPI seria `422`.

## Exemplo fictício

Processo `0000001-00.2025.8.26.0100`, tribunal de origem `TJSP` e `vara_origem` igual a `Vara de teste`.

| Vínculo | Fonte | Tipo | Grau | Sistema | Data de início | Capa |
| --- | --- | --- | --- | --- | --- | --- |
| 11 | TJSP 1º grau | `TRIBUNAL` | 1 | `ESAJ` | `2025-01-02` | Assunto 10, valor 10000 centavos, unidade Vara cível de teste |
| 12 | TJSP 2º grau | `TRIBUNAL` | 2 | `PJE` | `2025-02-01` | Ausente |
| 13 | DJSP | `DIARIO_OFICIAL` | 1 | `Site` | `2025-01-01` | Ausente |

No exemplo, todos os vínculos estão ativos, sem arquivamento e ligados ao TJSP pelo cadastro de suas fontes. Os IDs são ilustrativos. A ingestão grava o vínculo 11 como principal. A leitura entrega ESAJ, PJE e Site, nessa ordem. Para testar um processo com apenas diário, use um CNJ fictício distinto ligado somente à fonte DJSP. Nesse caso, o principal é nulo e `unidade_origem` vem de `vara_origem`.

### Leitura

`GET /api/v2/processos/numero_cnj/0000001-00.2025.8.26.0100` retorna `200` e o JSON abaixo.

```json
{
  "numero_cnj": "0000001-00.2025.8.26.0100",
  "unidade_origem": "Vara cível de teste",
  "fontes": [
    {"tipo": "TRIBUNAL", "grau": 1, "sistema": "ESAJ", "tribunal": "TJSP", "arquivado": false},
    {"tipo": "TRIBUNAL", "grau": 2, "sistema": "PJE", "tribunal": "TJSP", "arquivado": false},
    {"tipo": "DIARIO_OFICIAL", "grau": 1, "sistema": "Site", "tribunal": "TJSP", "arquivado": false}
  ]
}
```

Em `unidade_origem`, use a unidade da capa da primeira fonte da lista quando preenchida e `vara_origem` nos outros casos. A leitura não consulta `processo_fonte_principal_id`. Um CNJ de formato inválido retorna `400` com `{"erro": "cnj_invalido"}`. Um CNJ bem formado e ausente retorna `404` com `{"erro": "processo_nao_encontrado"}`.

### Ingestão

`POST /atualizar_processo` recebe JSON como `{"numero_cnj": "0000001-00.2025.8.26.0100"}` e usa esse número para consultar o provedor fictício. Quando a sincronização termina, retorna `200` com `{"numero_cnj": "0000001-00.2025.8.26.0100"}`. Uma entrada sem o campo, com valor inválido ou com JSON malformado retorna `400` com `{"erro": "entrada_invalida"}`. Um processo que o provedor não conhece retorna `404` com `{"erro": "processo_nao_encontrado"}`.

Repetir a mesma ingestão preserva os registros e seus IDs. Uma nova resposta pode atualizar campos de um vínculo existente. Uma fonte omitida pelo provedor permanece como estava. Para excluir logicamente um vínculo, o provedor entrega `deleted_at` preenchido. Essas são decisões do exercício.
