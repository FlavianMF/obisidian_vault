---
title: "Read grande de shot-mobile.png"
type: pattern
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [pattern, traycer-stellar-beaver-475de3cf1b9e]
candidate_id: "357fa5df"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Read grande de shot-mobile.png

# Contexto
O arquivo `shot-mobile.png` retorna uma quantidade significativa de dados, aproximadamente 88 mil caracteres em uma única solicitação. Isso pode levar a problemas de desempenho e uso excessivo de memória.

# Detalhes
Para lidar com esse problema, é recomendável buscar os dados necessários em partes, utilizando parâmetros `offset` e `limit`. Isso garante que o contexto permaneça pequeno e o sistema não seja sobrecarregado.

# Próximos passos
- Implementar a leitura de dados em partes usando `offset` e `limit`.
- Testar a implementação para garantir que o desempenho seja otimizado e que o contexto seja mantido pequeno.
- Documentar a solução para futuras referências.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
