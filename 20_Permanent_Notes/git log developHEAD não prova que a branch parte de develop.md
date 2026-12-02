---
title: "git log develop..HEAD não prova que a branch parte de develop"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-cosmic-wombat-0e033100fc43]
candidate_id: "5a98e2cd"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# git log develop..HEAD não prova que a branch parte de develop

## Contexto
O comando `git log develop..HEAD` é frequentemente usado para verificar se uma branch foi criada a partir de outra branch, como `develop`. No entanto, esse comando pode não refletir a verdadeira origem da branch.

## Detalhes
No caso específico de `traycer/cosmic-wombat`, o comando `git log develop..HEAD` mostrava 2 commits, mas a base era a ponta da feature (commit `27623cd`), não o merge (`41da801`). O comando `merge-base --is-ancestor origin/develop HEAD` deu falso, indicando que `develop` não é um antepassado de `HEAD`.

## Próximos passos
Para confirmar a origem da branch, é recomendável usar o comando `merge-base` para encontrar o commit comum entre `origin/develop` e `HEAD`. Em seguida, comparar os commits entre essa base e `HEAD` usando `git diff`.

## Conexões
- [[Design de Interface com Agente]]
