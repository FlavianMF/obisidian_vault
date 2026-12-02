---
title: "Stop hook roda a cada turno: o que ele grava precisa ser idempotente por sessão"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-obisidian-google-keep]
candidate_id: "0202d377"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Stop hook roda a cada turno: o que ele grava precisa ser idempotente por sessão

## Contexto
O Stop hook é responsável por disparar no final de cada turno. No entanto, ele está configurado para contar incrementamente a cada turno, o que pode levar a um aumento exponencial do contador ao longo da sessão.

## Detalhes
- O Stop dispara no fim de cada turno.
- Um contador é incrementado a cada disparo do Stop.
- É necessário contar ids de sessão distintos para verificar se o problema persiste na mesma sessão.

## Próximos passos
1. Implementar uma verificação de idempotência por sessão.
2. Testar o Stop hook várias vezes na mesma sessão para garantir que o contador não aumente exponencialmente.
3. Documentar os resultados dos testes.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
