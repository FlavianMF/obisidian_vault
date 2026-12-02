---
title: "Read grande de n-04.png"
type: pattern
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [pattern, traycer-residencia-cariri-projects-fierce-platypus-4b4176ff7fd5]
candidate_id: "d437ba16"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Read grande de n-04.png

## Contexto
O arquivo `n-04.png` retorna uma quantidade significativa de caracteres em uma única solicitação, o que pode levar a problemas de desempenho e uso excessivo de memória.

## Detalhes
- **Problema**: O arquivo `n-04.png` devolveu aproximadamente 324 mil caracteres em uma única solicitação.
- **Solução**: Para manter o contexto pequeno, é recomendável buscar e ler apenas o trecho necessário do arquivo, utilizando parâmetros de `offset` e `limit`.

## Próximos passos
- Implementar a leitura de pedaços específicos do arquivo `n-04.png`.
- Testar a implementação para garantir que o contexto seja mantido e o desempenho seja otimizado.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
