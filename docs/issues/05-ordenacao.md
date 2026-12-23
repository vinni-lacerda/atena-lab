# Ordenar fontes para a consulta

**Ordem 05 · Depois de Escolher e persistir a fonte principal**

Implemente a ordem de exibição descrita no [contrato da lista](../contrato.md#lista-de-fontes-na-leitura). A consulta da API precisa devolver todas as fontes ativas, inclusive quando mais de um sistema existe no mesmo grau.

## Critérios de aceite

- [ ] O exemplo retorna ESAJ, PJE e Site, nessa ordem. Alterar a ordem de inserção não altera a lista quando os critérios distinguem os vínculos.
- [ ] Dois sistemas de tribunal no mesmo grau coexistem. No grau 1, uma capa completa vence uma capa incompleta mesmo se a segunda data for mais recente, pela convenção do laboratório.
- [ ] Datas conhecidas precedem nulos dentro do mesmo grupo e o ID resolve o empate final. Inclua um caso com dois diários.
- [ ] Vínculo arquivado aparece com `arquivado=true` e vínculo excluído fica de fora. Um processo só com diário retorna o diário mesmo com principal nulo.
- [ ] Consultar a lista não atualiza o principal gravado.

## Teste primeiro

Monte dois vínculos de tribunal de sistemas diferentes e um de diário. Compare a lista completa de IDs. Por que um teste que verifica só o primeiro elemento passaria mesmo se a consulta perdesse outras fontes?
