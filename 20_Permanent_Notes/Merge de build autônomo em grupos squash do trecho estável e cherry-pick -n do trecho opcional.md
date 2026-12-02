---
title: "Merge de build autônomo em grupos: squash do trecho estável e cherry-pick -n do trecho opcional"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, autobuild-harness-tokens-vault]
candidate_id: "7f6bb934"
tier: "L1"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Merge de build autônomo em grupos: squash do trecho estável e cherry-pick -n do trecho opcional

## Contexto
O objetivo é dividir a branch do build em grupos por sprint, permitindo que commits específicos sejam incorporados de forma controlada.

## Detalhes
1. **Divisão da Branch**: A branch do build é dividida em grupos com base na sprint.
2. **Merge --squash**: Realiza um `git merge --squash` no grupo aceito, criando um commit consolidado para essa parte.
3. **Cherry-pick -n**: Realiza `git cherry-pick -n` no grupo opcional, permitindo a seleção de commits individuais para serem incorporados.
4. **Roda as Suítes**: Antes de cada commit, as suítes de teste devem ser executadas com `SECOND_BRAIN_STATE_DIR` temporário.
5. **Confirmação de Master**: Antes de prosseguir, é necessário confirmar se a branch master não foi alterada. Isso pode ser feito comparando `git diff --name-only` entre a base e o estado atual da branch.

## Próximos Passos
- Realizar a divisão da branch em grupos por sprint.
- Executar `git merge --squash` no grupo aceito.
- Realizar `git cherry-pick -n` no grupo opcional, selecionando commits individuais.
- Rodar as suítes de teste com `SECOND_BRAIN_STATE_DIR` temporário.
- Comparar `git diff --name-only` entre a base e o estado atual da branch para confirmar se master não foi alterada.

## Conexões
- [[Design de Interface com Agente]]
