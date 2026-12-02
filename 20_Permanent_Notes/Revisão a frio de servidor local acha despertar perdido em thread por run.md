---
title: "Revisão a frio de servidor local acha despertar perdido em thread por run"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, feat-agent-flows]
candidate_id: "e8248247"
tier: "L3"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Revisão a frio de servidor local acha despertar perdido em thread por run

## Contexto
O problema ocorre no servidor local, onde uma thread de drive por run perdia o kick feito durante o estado BLOCKED. O approve era gravado posteriormente, resultando em um estado inconsistente.

## Detalhes
- **Problema**: A thread perdia o kick feito durante o BLOCKED.
- **Correção**: 
  - Conjunto again sob lock.
  - A thread repete drive.
  - Religar runs ativos na partida.
- **Teste**: O teste de dedupe fixava o bug como correto.

## Próximos passos
- Realizar testes adicionais para garantir que a correção não introduza novos bugs.
- Documentar a correção e o processo de revisão para futuras referências.

## Conexões
- [[Design de Interface com Agente]]
