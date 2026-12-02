---
title: "Editar o dotfiles num worktree não ativa nada: ~/.claude aponta para o checkout principal"
type: concept
created: 2026-11-13
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [dotfiles, worktree, claude]
source_inbox: "527dc406-editar-o-dotfiles-num-worktree-nao-ativa-nada-claude-aponta.md"
tier: "L3"
score: 0.827
provenance: sb-nightly-triage
confidence: low
---

# Editar o dotfiles num worktree não ativa nada: ~/.claude aponta para o checkout principal

~/.claude/settings.json e ~/.claude/hooks são symlinks para /home/flv/dotfiles (master). Um hook ou setting criado na branch de um worktree Traycer só vale depois do merge no checkout principal, que pode ter mudanças não commitadas em claude/settings.json e claude/CLAUDE.md. Confira o conflito antes de mesclar.

# Editar o dotfiles num worktree não ativa nada: ~/.claude aponta para o checkout principal

## Contexto
Quando se tenta editar o arquivo `~/.claude/settings.json` ou `~/.claude/hooks` em um worktree do Git, as alterações não são refletidas no checkout principal. Isso ocorre porque `~/.claude` é um symlink para `/home/flv/dotfiles` (master).

## Detalhes
- **Symlinks**: `~/.claude/settings.json` e `~/.claude/hooks` são symlinks que apontam para `/home/flv/dotfiles`.
- **Worktree**: O worktree Traycer está sendo usado para desenvolvimento.
- **Problema**: Alterações feitas no worktree Traycer não são refletidas no checkout principal até que sejam mescladas.
- **Conflito**: Se houver mudanças não commitadas em `claude/settings.json` e `claude/CLAUDE.md` no checkout principal, pode ocorrer conflito ao mesclar.

## Próximos passos
1. **Verifique as alterações**: Antes de mesclar, verifique se há mudanças não commitadas em `claude/settings.json` e `claude/CLAUDE.md`.
2. **Resolva conflitos**: Se houver conflitos, resolva-os manualmente.
3. **Mesclar**: Mesclar as alterações do worktree Traycer no checkout principal.

---

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
