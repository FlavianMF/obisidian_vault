---
title: "Read grande de base-04.png"
type: pattern
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [pattern, traycer-residencia-cariri-projects-fierce-platypus-4b4176ff7fd5]
candidate_id: "9fded5bd"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Read grande de base-04.png

## Contexto
O arquivo `base-04.png` retorna um volume significativo de dados, aproximadamente 137 mil caracteres em uma única solicitação. Isso pode levar a problemas de desempenho e uso excessivo de memória.

## Detalhes
Para lidar com este problema, é recomendável buscar os dados necessários antes de ler o arquivo completo. Ao fazer isso, é possível especificar um `offset` e um `limit` para controlar a quantidade de dados lidos por solicitação. Isso mantém o contexto pequeno e eficiente.

## Próximos passos
- Implementar a leitura de dados com `offset` e `limit` em todas as solicitações que envolvam `base-04.png`.
- Testar a implementação para garantir que o desempenho e a utilização de memória sejam otimizados.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
