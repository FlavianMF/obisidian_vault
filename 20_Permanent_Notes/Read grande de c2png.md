---
title: "Read grande de c2.png"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, outlet_promo]
candidate_id: "885d928f"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Read grande de c2.png

## Contexto
c2.png devolveu ~338 mil caracteres de uma vez, o que pode levar a problemas de desempenho e uso excessivo de memória.

## Detalhes
Para evitar esses problemas, é recomendável buscar os dados necessários em partes menores, utilizando parâmetros como `offset` e `limit`. Isso garante que o contexto seja mantido pequeno e eficiente.

## Próximos passos
- Implementar a leitura de dados em partes menores usando `offset` e `limit`.
- Testar a implementação para garantir que não haja perda de contexto.
- Monitorar o desempenho após a implementação.

## Conexões
- [[Design de Interface com Agente]]
