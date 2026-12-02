---
title: "Baseline do .used mistura sessões de smoke e de avaliação"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, autobuild-harness-tokens-vault]
candidate_id: "58c47039"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Baseline do .used mistura sessões de smoke e de avaliação

## Contexto
Desde 2026-11-05 há 646 .injected mas só 24 transcritos. Tirar smoke e sessões do cwd de avaliação deixa 16 reais, 0 com read de nota.

## Detalhes
- **Project**: autobuild-harness-tokens-vault
- **Source**: agent
- **Count**: 1
- **Sessions**: 1
- **Session IDs**: [5b3a1599-6c51-41df-ac0e-c76f78cfb290]

## Próximos passos
- Filtre por cwd antes de medir.
- Use SECOND_BRAIN_STATE_DIR temporário nos testes.

## Conexões
- [[Design de Interface com Agente]]
