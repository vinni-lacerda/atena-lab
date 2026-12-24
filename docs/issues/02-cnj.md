# Normalizar CNJ e localizar o processo

**Ordem 02 · Depois de Criar o schema SQLite**

Implemente uma função que use expressão regular para normalizar os dois formatos aceitos e uma consulta assíncrona por número normalizado, que receba uma `AsyncSession`. Essa consulta será usada pelo GET do laboratório. Use o segmento do CNJ para identificar o tribunal de origem do exemplo.

## Critérios de aceite

- [ ] `00000010020258260100` e `0000001-00.2025.8.26.0100` normalizam para o mesmo valor com pontuação.
- [ ] Entrada vazia, quantidade errada de dígitos, separadores em locais errados, letras e dígitos fora do ASCII são rejeitados.
- [ ] O segmento `8.26` resolve para TJSP no exemplo, independentemente de as fontes do processo serem ESAJ ou PJE.
- [ ] A busca com `select` localiza um registro com ambas as formas do número. Um CNJ bem formado que ainda não existe produz um resultado de ausência.

## Teste primeiro

Faça testes separados para formato inválido e processo ausente. Por que `\d` aceita mais do que os dígitos de 0 a 9 em Python? Que informação a rota HTTP vai precisar preservar para responder com códigos diferentes nesses dois casos?
