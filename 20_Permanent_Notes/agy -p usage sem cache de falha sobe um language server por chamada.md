---
title: "agy -p /usage sem cache de falha sobe um language server por chamada"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, outlet_promo]
candidate_id: "ee09f0ac"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# agy -p /usage sem cache de falha sobe um language server por chamada

## Contexto
O poller `agy -p /usage` é responsável por monitorar o uso de algum serviço ou recurso, mas apresenta um comportamento inesperado quando não há cache. Quando a chamada falha, ele sobe um language server por consulta, o que resulta em sessões curtas e aumenta o número de logs.

## Detalhes
- **Comportamento**: Quando `agy -p /usage` falha, ele gera uma sessão curta por consulta.
- **Logs**: 275 logs encontrados em `~/.gemini/antigravity-cli/log`.
- **Avisos**: Avisos 'not logged into Antigravity' e GeminiDir relativo são considerados benignos em modo `-p`.

## Armadilhas
- **Sobrecarga de recursos**: O comportamento inesperado pode levar a sobrecarga de recursos, especialmente se o poller for chamado com frequência.
- **Logs excessivos**: A geração de logs adicionais pode ocupar espaço e dificultar a análise.

## Próximos passos
- Implementar cache para falhas.
- Investigar por que `agy -p /usage` sobe um language server por consulta em caso de falha.
- Verificar se os avisos 'not logged into Antigravity' e GeminiDir relativo são realmente benignos em modo `-p`.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
