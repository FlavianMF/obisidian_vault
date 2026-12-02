---
title: "Read grande de shot-light.png"
type: pattern
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [pattern, traycer-stellar-beaver-475de3cf1b9e]
candidate_id: "5f165619"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Read grande de shot-light.png

## Contexto
O arquivo `shot-light.png` retorna aproximadamente 120 mil caracteres de uma única solicitação. Isso pode levar a problemas de desempenho e uso excessivo de memória.

## Detalhes
Para evitar esses problemas, é recomendável buscar o arquivo em partes menores, utilizando parâmetros como `offset` e `limit`. Isso garante que o contexto seja mantido pequeno e eficiente.

## Próximos passos
- Implementar a leitura do arquivo em partes menores.
- Testar a implementação para garantir que o desempenho e a memória sejam otimizados.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
