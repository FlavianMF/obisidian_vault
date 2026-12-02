---
title: "Read grande de qa-390.png"
type: pattern
created: 2026-11-21
moc: "Painel de Projetos"
tags: [pattern, projects-dashboard-v2]
candidate_id: "f2c932b1"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Read grande de qa-390.png

## Contexto
O arquivo `qa-390.png` retorna aproximadamente 449 mil caracteres em uma única solicitação, o que pode levar a problemas de desempenho e uso excessivo de memória.

## Detalhes
Para evitar esses problemas, é recomendado buscar e ler apenas o trecho necessário do arquivo, utilizando parâmetros de `offset` e `limit`. Isso manterá o contexto pequeno e eficiente.

## Próximos passos
- Implementar a leitura de pedaços do arquivo `qa-390.png` usando `offset` e `limit`.
- Testar a implementação para garantir que o desempenho seja otimizado e que o contexto permaneça consistente.

## Conexões
- [[Painel de Projetos]]
