---
title: "Read grande de runner.py"
type: pattern
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [pattern, traycer-flows-editor-soft-walrus-d0e0bfa447c8]
candidate_id: "1248d74a"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Read grande de runner.py

## Contexto
O arquivo `runner.py` está retornando aproximadamente 47 mil caracteres de uma vez, o que pode levar a problemas de desempenho e uso excessivo de memória.

## Detalhes
Para otimizar a performance, é recomendável buscar e ler apenas o trecho necessário do arquivo, utilizando parâmetros como `offset` e `limit`. Isso mantém o contexto pequeno e reduz o consumo de recursos.

## Próximos passos
- Implementar a leitura por partes em `runner.py`.
- Testar a performance após a implementação.
- Monitorar o uso de memória e tempo de execução.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
