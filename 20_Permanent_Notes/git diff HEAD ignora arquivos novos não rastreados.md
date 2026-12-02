---
title: "git diff HEAD ignora arquivos novos não rastreados"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, fix-flows-t8-defects]
candidate_id: "69229234"
tier: "L3"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# git diff HEAD ignora arquivos novos não rastreados

## Contexto
O comando `git diff HEAD --numstat` é frequentemente usado para contar as linhas de código alteradas entre a versão atual e o último commit. No entanto, ele não inclui arquivos novos que foram criados mas ainda não foram adicionados ao índice do Git.

## Detalhes
Quando se usa `git diff HEAD --numstat`, arquivos novos que não estão no índice são ignorados. Isso pode levar a erros em contagens de linhas de código, especialmente em processos de review de código onde o número exato de linhas alteradas é crucial.

## Próximos passos
Para incluir arquivos novos na contagem de linhas alteradas, use um dos seguintes métodos:
1. **Inclua arquivos novos no índice:** `git add -N`
2. **Liste arquivos novos:** `git ls-files --others --exclude-standard`

Essas ações garantirão que todos os arquivos relevantes sejam considerados na contagem de linhas alteradas.

## Conexões
- [[Design de Interface com Agente]]
