---
title: "Read grande de bottoms600.png"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, outlet_promo-ev]
candidate_id: "e8724ed0"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Read grande de bottoms600.png

## Contexto
O arquivo `bottoms600.png` retorna um volume significativo de dados, aproximadamente 509 mil caracteres em uma única solicitação. Isso pode levar a problemas de desempenho e uso excessivo de memória.

## Detalhes
Para evitar esses problemas, é recomendável buscar o arquivo antes de ler seu conteúdo completo. Ao fazer isso, se pode especificar um `offset` e um `limit` para controlar quantos caracteres são lidos por vez, mantendo assim o contexto dentro de limites gerenciáveis.

## Próximos passos
- Implementar a leitura do arquivo `bottoms600.png` com `offset` e `limit`.
- Testar a implementação para garantir que o desempenho e o uso de memória sejam otimizados.

## Conexões
- [[Design de Interface com Agente]]
