---
title: "usage_baseline.sh --sidechain não filtra isSidechain no main"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-obisidian-google-keep]
candidate_id: "9aecd1f3"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# usage_baseline.sh --sidechain não filtra isSidechain no main

## Contexto
O script `usage_baseline.sh` é usado para calcular métricas de uso, com dois modos principais: o padrão e o `--sidechain`. No modo padrão, o script filtra os dados onde `isSidechain` é verdadeiro. No entanto, no modo `--sidechain`, o script soma os dados do `main` sem aplicar o filtro `isSidechain`.

## Detalhes
- **Modo Padrão**: Filtra os dados onde `isSidechain` é verdadeiro.
- **Modo --sidechain**: Soma os dados do `main` sem filtrar por `isSidechain`.
- **Arquivo Affected**: O mesmo arquivo que contém ambos os modos de cálculo.

## Próximos Passos
- Fixar um modo específico para replicação do cálculo.
- Documentar a diferença entre os dois modos em relação ao filtro `isSidechain`.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
