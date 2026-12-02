---
title: "Read grande de proto-paralelo-slide2.png"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, artifacts]
candidate_id: "577e8241"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Read grande de proto-paralelo-slide2.png

## Contexto
O arquivo `proto-paralelo-slide2.png` devolveu uma quantidade significativa de caracteres de uma só vez, o que pode levar a problemas de desempenho e uso excessivo de memória.

## Detalhes
- **Arquivo**: proto-paralelo-slide2.png
- **Caracteres devolvidos**: ~118 mil
- **Solução sugerida**: Buscar antes e ler apenas o trecho necessário (usando offset/limit) para manter o contexto pequeno.

## Próximos passos
- Implementar a leitura do arquivo em partes usando offset/limit.
- Testar a implementação para garantir que o desempenho seja otimizado e o uso de memória seja controlado.

## Conexões
- [[Design de Interface com Agente]]
