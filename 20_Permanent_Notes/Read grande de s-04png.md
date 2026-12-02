---
title: "Read grande de s-04.png"
type: pattern
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [pattern, traycer-residencia-cariri-projects-fierce-platypus-4b4176ff7fd5]
candidate_id: "581633fb"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Read grande de s-04.png

## Contexto
O arquivo `s-04.png` retorna uma quantidade significativa de caracteres em uma única solicitação, o que pode levar a problemas de desempenho e uso excessivo de memória.

## Detalhes
Ao ler arquivos grandes, é recomendável buscar e ler apenas o trecho necessário, utilizando parâmetros como `offset` e `limit`. Isso mantém o contexto pequeno e eficiente.

## Próximos passos
- Implementar a leitura de arquivos grandes usando `offset` e `limit`.
- Testar a implementação para garantir que o desempenho seja otimizado.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
