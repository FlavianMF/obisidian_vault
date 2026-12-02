---
title: "Read grande de d2.png"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, outlet_promo]
candidate_id: "1355190b"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Read grande de d2.png

## Contexto
d2.png é um arquivo que retorna uma quantidade significativa de dados, aproximadamente 558 mil caracteres em uma única solicitação.

## Detalhes
Para manter o contexto gerenciado e evitar problemas de desempenho, é recomendável buscar os dados necessários em partes. Isso pode ser feito utilizando parâmetros como `offset` e `limit`, permitindo que apenas o trecho específico dos dados seja lido.

## Próximos passos
- Implementar a leitura de dados em partes usando `offset` e `limit`.
- Testar a implementação para garantir que o contexto permaneça pequeno e que os dados sejam lidos corretamente.

## Conexões
- [[Design de Interface com Agente]]
