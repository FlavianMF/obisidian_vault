---
title: "Read grande de index.md"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, eval-round-02]
candidate_id: "cee4c2df"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Read grande de index.md

## Contexto
O arquivo `index.md` está retornando um volume significativo de dados, aproximadamente 46 mil caracteres em uma única solicitação. Isso pode levar a problemas de desempenho e uso excessivo de memória.

## Detalhes
- **Problema**: O arquivo `index.md` devolveu um grande volume de dados em uma única solicitação.
- **Solução**: Antes de buscar o conteúdo, é recomendável realizar uma busca para determinar o tamanho do conteúdo. Em seguida, ler apenas o trecho necessário (usando offset e limit) para manter o contexto pequeno.

## Próximos passos
1. Implementar a lógica para buscar o tamanho do conteúdo de `index.md`.
2. Modificar a solicitação para ler apenas o trecho necessário.
3. Testar a implementação para garantir que o desempenho e o uso de memória sejam otimizados.

## Conexões
- [[Design de Interface com Agente]]
