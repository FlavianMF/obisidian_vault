---
title: "Evaluator com fixtures só no histórico impede relançamento"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, autobuild-vault]
candidate_id: "251042cc"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Evaluator com fixtures só no histórico impede relançamento

## Contexto
No processo de autobuild, o Evaluator guarda comandos de fixture (s3b a s3g) apenas na conversa e o ev_dir no scratchpad /tmp da sessão. Isso resulta em um novo Evaluator não ser capaz de reproduzir a rodada corretamente.

## Detalhes
- **Problema**: O estado do Evaluator não é persistido entre as rodadas, impedindo que novos Evaluators reconstruam o contexto necessário.
- **Solução sugerida**: Exija que todos os scripts de fixture e de quebra sejam movidos para o diretório `autobuild-state/<build>/evaluator-bin/` no final de cada rodada. O estado do Evaluator deve ser atualizado para apontar para esses caminhos.

## Próximos passos
- Revisar a implementação do Evaluator para garantir que os comandos de fixture e de quebra sejam corretamente movidos.
- Atualizar o processo de autobuild para incluir a movimentação dos scripts de fixture e de quebra para o diretório `autobuild-state/<build>/evaluator-bin/`.
- Testar o novo processo para garantir que ele resolva o problema.

## Conexões
- [[Design de Interface com Agente]]
