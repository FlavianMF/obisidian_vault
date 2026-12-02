---
title: "Subagentes no mesmo worktree: git stash e pkill -f quebram o trabalho"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [git, bash, subagents, worktree]
source_inbox: "4c7888ea-subagentes-no-mesmo-worktree-git-stash-e-pkill-f-quebram-o-t.md"
tier: "L3"
score: 0.823
provenance: sb-nightly-triage
confidence: low
---

# Subagentes no mesmo worktree: git stash e pkill -f quebram o trabalho

Proibir stash/reset/checkout no prompt e dividir por diretório. pkill -f mata o shell (exit 144); matar por PID.

# Subagentes no mesmo worktree: git stash e pkill -f quebram o trabalho

## Contexto
Subagente em paralelo rodou `git stash/pop` enquanto outro editava: proibir stash/reset/checkout no prompt e dividir por diretório. Também: `pkill -f` ou `pgrep -f` com padrão presente na própria linha do Bash mata o shell (exit 144); matar por PID.

## Detalhes
- **Problema**: Subagente em paralelo rodou `git stash/pop` enquanto outro editava, causando conflitos.
- **Solução**: Proibir `stash/reset/checkout` no prompt e dividir o trabalho por diretórios.
- **Armadilhas**:
  - `pkill -f` ou `pgrep -f` com padrão presente na própria linha do Bash mata o shell (exit 144).
  - Matar por PID.
- **Próximos passos**:
  - Implementar regras para evitar `stash/reset/checkout` no prompt.
  - Dividir o trabalho em diretórios separados.
  - Testar `pkill -f` e `pgrep -f` para evitar matação do shell.

## Conexões
- [[Design de Interface com Agente]]
