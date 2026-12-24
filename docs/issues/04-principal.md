# Escolher e persistir a fonte principal

**Ordem 04 · Depois de Consultar fontes e capas de um processo**

Implemente a [regra de seleção](../contrato.md#fonte-principal-na-ingestão) e persista o ID do vínculo vencedor no processo. Teste a decisão com cenários pequenos e a gravação consultando o SQLite em uma nova sessão depois da seleção.

## Critérios de aceite

- [ ] No exemplo principal, ESAJ de 1º grau vence PJE de 2º grau e o diário. Um processo com apenas diário fica com principal nulo.
- [ ] No grau 1, uma capa com assunto preenchido e valor positivo vence outra incompleta, mesmo se a fonte incompleta tiver data mais recente.
- [ ] No empate após a comparação de capa, o grau 1 privilegia a data mais recente. Do grau 2 em diante, vence a mais antiga. Data nula perde para data conhecida e o menor ID resolve o empate restante.
- [ ] Arquivamento não elimina um candidato. Excluir logicamente o principal e recalcular promove o próximo elegível ou limpa o principal se ele era o último.
- [ ] A referência persistida aponta para um vínculo do próprio processo.

## Teste primeiro

Comece com um teste que compare dois graus e um diário. Depois crie casos que mudam um critério por vez. Por que usar uma única fixture com todos os critérios pode esconder um erro de desempate?
