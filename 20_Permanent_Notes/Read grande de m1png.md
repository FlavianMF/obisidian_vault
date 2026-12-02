---
title: "Read grande de m1.png"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, outlet_promo]
candidate_id: "95fc4a42"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Read grande de m1.png

## Contexto
m1.png devolveu ~331 mil caracteres de uma vez, o que pode levar a problemas de desempenho e uso excessivo de memória.

## Detalhes
Para evitar esses problemas, é recomendável buscar apenas o trecho necessário da imagem (usando offset e limit) ao invés de ler todo o conteúdo de uma só vez. Isso mantém o contexto pequeno e reduz o impacto no desempenho do sistema.

## Próximos passos
- Implementar a leitura de m1.png com offset e limit.
- Testar a implementação para garantir que o desempenho seja otimizado.

## Conexões
- [[Design de Interface com Agente]]
