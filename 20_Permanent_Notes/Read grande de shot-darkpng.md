---
title: "Read grande de shot-dark.png"
type: pattern
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [pattern, traycer-stellar-beaver-475de3cf1b9e]
candidate_id: "6817d37d"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Read grande de shot-dark.png

## Contexto
shot-dark.png é um arquivo que retorna uma quantidade significativa de dados em uma única solicitação. Isso pode levar a problemas de desempenho e uso excessivo de memória.

## Detalhes
- **Arquivo**: shot-dark.png
- **Problema**: Devolve ~123 mil caracteres de uma vez.
- **Solução**: Antes de ler o arquivo, buscar e ler apenas o trecho necessário (usando offset/limit) para manter o contexto pequeno.

## Próximos passos
- Implementar a leitura do arquivo com suporte a offset/limit.
- Testar a implementação para garantir que o desempenho seja otimizado e o uso de memória seja controlado.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
