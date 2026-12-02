---
title: "Worktree por run não traz arquivos ignorados pelo git"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-flows-editor-soft-walrus-d0e0bfa447c8]
candidate_id: "fea0cd49"
tier: "L3"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Worktree por run não traz arquivos ignorados pelo git

# Contexto
O problema ocorre no projeto `traycer-flows-editor-soft-walrus-d0e0bfa447c8` ao usar worktrees em conjunção com o flows-editor. O arquivo `.claude/` está listado no `.gitignore`, e uma nova worktree não inclui esses arquivos.

# Detalhes
Quando o cwd do filho é alterado para a worktree, as saídas relativas são direcionadas para lá, mas o motor do flows-editor confere em `state[repo]` e não percebe essas saídas. Isso resulta em um diff_lines medido no checkout principal que fica perto de 0, causando a pulsação do review.

# Próximos passos
- Revise toda a resolução de caminho e métrica de diff.
- Garanta que o cwd seja corretamente configurado para evitar problemas com worktrees.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
