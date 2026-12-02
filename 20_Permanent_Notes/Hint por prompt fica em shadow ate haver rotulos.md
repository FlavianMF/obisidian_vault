---
title: "Hint por prompt fica em shadow ate haver rotulos"
type: decision
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [decision, autobuild-harness-tokens-vault]
candidate_id: "72c4f144"
tier: "L3"
score: 0.9
provenance: sb-nightly-triage
confidence: low
---

# Hint por prompt fica em shadow ate haver rotulos

## Contexto
Em um projeto chamado "autobuild-harness-tokens-vault", foi observado que, em 467 prompts, apenas 12 emitiriam hint com precisão perto de 35%. Além disso, poucos desses prompts estavam em estado .opened.

## Detalhes
- **Projeto**: autobuild-harness-tokens-vault
- **Fonte**: agent
- **Contagem**: 1 prompt
- **Sessões**: 1
- **ID da Sessão**: 7c6c76f8-fc50-4c2a-82dd-69a213b115bf

## Próximos passos
Rotular amostra de prompts antes de ligar active para melhorar a precisão do hint.

## Conexões
- [[Design de Interface com Agente]]
