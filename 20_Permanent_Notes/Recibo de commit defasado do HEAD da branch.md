---
title: "Recibo de commit defasado do HEAD da branch"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, flows-editor]
candidate_id: "6c7ea869"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Recibo de commit defasado do HEAD da branch

## Contexto
O candidato recebeu um recibo de commit que listou 3 commits, mas a branch local tinha 7 commits à frente de main. Antes de abrir um Pull Request (PR), é necessário verificar se os commits listados no recibo estão corretos.

## Detalhes
1. **Recibo de commit**: Listou 3 commits.
2. **Branch local**: Tem 7 commits à frente de main.
3. **Ação necessária**: Comparar `git log origin/main..HEAD` com a lista do recibo e verificar o diff com `git diff --shortstat`.

## Próximos passos
1. Executar `git log origin/main..HEAD` para visualizar os commits que estão à frente de main.
2. Comparar a saída com a lista do recibo para garantir que todos os commits listados estão corretos.
3. Se necessário, ajustar o recibo ou atualizar a branch local antes de abrir o PR.

## Conexões
- [[Design de Interface com Agente]]
