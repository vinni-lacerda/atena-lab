# Consultar fontes e capas de um processo

**Ordem 03 · Depois de Normalizar CNJ e localizar o processo**

Faça a consulta dos vínculos de um processo e carregue os dados de cada fonte, do seu tribunal e da capa opcional. Declare os relacionamentos nos models e carregue-os na própria consulta, com `selectinload` ou `joinedload`. A mesma consulta deve servir para a seleção do principal e para a leitura das fontes.

## Critérios de aceite

- [ ] O [processo fictício](../contrato.md#exemplo-fictício) tem três vínculos distintos. Cada vínculo fornece o ID do vínculo, tipo, grau, sistema, sigla do tribunal, data de início, arquivamento e dados da capa quando presente.
- [ ] Uma fonte sem capa aparece normalmente no resultado. Um processo sem fontes tem uma lista vazia.
- [ ] Vínculos excluídos logicamente ficam fora da lista ativa. Um vínculo arquivado com `deleted_at` nulo continua na lista.
- [ ] A consulta de um processo não retorna vínculos cadastrados para outro processo.
- [ ] Fonte, tribunal e capa continuam acessíveis depois que a sessão é fechada.

## Teste primeiro

Monte dois processos em um banco em memória. Inclua no primeiro ao menos um vínculo sem capa, um arquivado e um excluído. Qual tipo de junção mantém o vínculo quando a capa está ausente? O que acontece ao acessar um relacionamento que não foi carregado em uma sessão assíncrona?
