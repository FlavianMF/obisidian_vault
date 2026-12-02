---
title: "Ticket de agente diz que o arquivo mudou, mas o worktree guarda cópia antiga"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-dotfiles-clever-falcon-ce15281455b8]
candidate_id: "4ce5766b"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Ticket de agente diz que o arquivo mudou, mas o worktree guarda cópia antiga

## Contexto
Um agente informou que um arquivo foi atualizado, mas a verificação do worktree revelou uma cópia antiga. Isso pode ocorrer quando arquivos não rastreados (como aqueles em `~/dotfiles`) são modificados diretamente no filesystem.

## Detalhes
- **Arquivos não rastreados**: Existem arquivos em `~/dotfiles` que não estão sendo rastreados pelo Git.
- **Worktree**: O worktree pode estar armazenando uma cópia antiga dos arquivos, enquanto o filesystem foi atualizado.
- **Agente**: O agente informou que apenas `~/dotfiles/bin` foi atualizado.

## Próximos passos
- Compare a versão do arquivo no worktree com a versão no filesystem usando `diff -q`.
- Se houver diferenças, confirme com o agente qual é a versão correta.
- Atualize o worktree conforme necessário para refletir as mudanças no filesystem.

## Conexões
- [[Design de Interface com Agente]]
