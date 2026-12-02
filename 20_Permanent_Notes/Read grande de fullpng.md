---
title: "Read grande de full.png"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, outlet_promo]
candidate_id: "2e8e1797"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Read grande de full.png

## Contexto
O arquivo `full.png` é responsável por retornar uma quantidade significativa de dados, aproximadamente 415 mil caracteres de uma só vez. Isso pode levar a problemas de desempenho e uso excessivo de memória.

## Detalhes
Para evitar esses problemas, é recomendável buscar o arquivo em partes, utilizando parâmetros como `offset` e `limit`. Isso permite manter o contexto pequeno e eficiente, evitando o bloqueio do sistema devido ao volume de dados.

## Próximos passos
- Implementar a leitura de `full.png` em partes usando `offset` e `limit`.
- Testar a implementação para garantir que o desempenho e a usabilidade sejam otimizados.

## Conexões
- [[Design de Interface com Agente]]
