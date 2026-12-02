---
title: "Read grande de m.png"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, outlet_promo]
candidate_id: "e6694de4"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Read grande de m.png

## Contexto
m.png é um recurso que retorna uma quantidade significativa de dados em uma única solicitação, aproximadamente 58 mil caracteres.

## Detalhes
Para evitar problemas de desempenho e manter o contexto pequeno, é recomendável buscar apenas o trecho necessário dos dados utilizando parâmetros de offset e limit na solicitação.

## Próximos passos
- Implementar a lógica para buscar e ler apenas o trecho necessário de m.png.
- Testar a implementação em diferentes cenários para garantir que o desempenho seja otimizado.

## Conexões
- [[Design de Interface com Agente]]
