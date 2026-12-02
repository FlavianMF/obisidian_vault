---
title: "Read grande de flows-ui-mvp-4-5-seletor-de-run.plan.md"
type: pattern
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [pattern, traycer-mvp4-5]
candidate_id: "350e5132"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Read grande de flows-ui-mvp-4-5-seletor-de-run.plan.md

# Contexto
O documento `flows-ui-mvp-4-5-seletor-de-run.plan.md` contém uma quantidade significativa de dados, aproximadamente 42 mil caracteres. Este tamanho pode levar a problemas de desempenho e uso excessivo de memória.

# Detalhes
Ao ler arquivos grandes, é recomendável buscar e ler apenas o trecho necessário, utilizando parâmetros como `offset` e `limit`. Isso ajuda a manter o contexto pequeno e eficiente, evitando problemas de desempenho.

# Próximos passos
- Implementar a leitura de arquivos grandes utilizando `offset` e `limit`.
- Testar a implementação em diferentes cenários para garantir que o desempenho seja otimizado.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
