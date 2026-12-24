# Sincronizar dados de um provedor fictício

**Ordem 07 · Depois de Expor a leitura por número CNJ**

Crie um provedor em memória que devolva os dados do exemplo por CNJ. Implemente a sincronização como uma função assíncrona que abra uma transação, grave ou atualize os registros e recalcule o principal antes do commit. Teste o serviço diretamente antes de expor o POST.

## Critérios de aceite

- [ ] A primeira sincronização grava os dados do processo, seus tribunais, fontes, vínculos e capas. A consulta já construída encontra ESAJ, PJE e Site.
- [ ] Repetir o mesmo payload preserva IDs e quantidades. Uma alteração de capa ou arquivamento atualiza o vínculo existente.
- [ ] Uma fonte omitida permanece como estava. Um `deleted_at` explícito retira a fonte da leitura ativa e dispara o recálculo do principal.
- [ ] Se uma falha ocorrer depois de uma gravação intermediária, a transação desfaz as alterações e o estado anterior continua consistente.
- [ ] Um número que o provedor fictício não conhece deixa o banco intacto.

## Teste primeiro

Sincronize o mesmo processo duas vezes e consulte os IDs e as quantidades após cada execução. Depois force um erro no último passo. Quais gravações devem usar a mesma `AsyncSession` para o rollback cobrir toda a operação? Qual é a diferença entre `flush` e `commit`?
