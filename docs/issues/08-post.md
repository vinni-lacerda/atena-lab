# Expor a ingestão e testar o fluxo completo

**Ordem 08 · Depois de Sincronizar dados de um provedor fictício**

Implemente `POST /atualizar_processo`, com um model do Pydantic que valide o corpo e o CNJ, e exercite a escrita e a leitura no mesmo banco SQLite. Adicione ao README comandos locais para executar a sequência completa.

## Critérios de aceite

- [ ] Um banco novo responde `404` no GET para o processo fictício. Depois de um POST válido, o mesmo GET responde `200` com as três fontes ordenadas.
- [ ] Um segundo POST com os mesmos dados preserva o resultado e não duplica registros.
- [ ] JSON malformado, campo ausente e CNJ inválido retornam `400`. Provedor sem o processo retorna `404`. As falhas seguem o [contrato de ingestão](../contrato.md#ingestão).
- [ ] Um teste de ponta a ponta inicia com um banco vazio temporário e usa somente as rotas para importar e ler seu exemplo. A suíte completa roda com `python -m pytest -v`.

## Teste primeiro

Faça GET, POST e GET no mesmo teste, verificando o status de cada passo e a lista de sistemas no final. Que erro passaria despercebido se o teste já começasse com o processo no banco?
