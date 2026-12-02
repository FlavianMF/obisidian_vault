---
title: "Read grande de s-03.png"
type: pattern
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [pattern, traycer-residencia-cariri-projects-fierce-platypus-4b4176ff7fd5]
candidate_id: "08221c11"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Read grande de s-03.png

## Contexto
O arquivo `s-03.png` retorna um grande volume de dados, aproximadamente 236 mil caracteres em uma única solicitação. Isso pode levar a problemas de desempenho e uso excessivo de memória.

## Detalhes
Para lidar com este problema, é recomendável buscar os dados necessários antes de ler o arquivo completo. Ao fazer isso, é possível especificar um intervalo (offset/limit) para limitar o tamanho do trecho lido, mantendo o contexto pequeno e eficiente.

## Próximos passos
- Implementar a leitura de dados com offset e limit.
- Testar a implementação em diferentes cenários para garantir que o desempenho seja otimizado.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
