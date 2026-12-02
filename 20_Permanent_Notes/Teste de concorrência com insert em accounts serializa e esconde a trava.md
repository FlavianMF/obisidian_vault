---
title: "Teste de concorrência com insert em accounts serializa e esconde a trava"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo-ev-prd2-3]
candidate_id: "62dc7316"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Teste de concorrência com insert em accounts serializa e esconde a trava

## Contexto
Durante o teste de corrida (pg_advisory_xact_lock) no projeto `outlet_promo-ev-prd2-3`, foi observado que o usuário novo serializa as sessões no insert de accounts on conflict, resultando em uma trava que nunca é exercida. Este comportamento foi notado durante a execução do purge de auth.

## Detalhes
- **Projeto**: outlet_promo-ev-prd2-3
- **Fonte**: agent
- **Contagem**: 1
- **Sessões**: 1
- **IDs de Sessão**: [39a5451b-718e-4e4c-a45d-ed294c47c36e]

## Armadilhas
- **Trava não exercida**: O insert em accounts on conflict serializa as sessões, mas a trava nunca é exercida, o que pode levar a comportamentos inesperados.
- **Cascade de sessions esconde delete explícito**: No purge de auth, semeie refresh_tokens com session_id nulo para evitar que o cascade de sessions esconda o delete explícito, resultando em mutações sobreviventes.

## Próximos passos
- Verificar se a trava não exercida é um comportamento esperado ou se é um bug.
- Implementar uma verificação adicional para garantir que o delete explícito seja respeitado durante o purge de auth.

## Conexões
- [[Design de Interface com Agente]]
