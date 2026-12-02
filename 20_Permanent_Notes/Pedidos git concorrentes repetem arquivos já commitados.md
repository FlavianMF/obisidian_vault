---
title: "Pedidos git concorrentes repetem arquivos já commitados"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-dotfiles-control-pc]
candidate_id: "3eece0ad"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Pedidos git concorrentes repetem arquivos já commitados

## Contexto
Em projetos que utilizam worktrees compartilhados, múltiplos agentes podem tentar fazer commits sobre o mesmo arquivo simultaneamente. Isso pode levar a conflitos e a duplicação de commits.

## Detalhes
Quando isso acontece, é importante verificar o histórico do arquivo com `git log -- <arquivo>` para ver se o arquivo já foi commitado anteriormente. Além disso, `git status` pode mostrar que o arquivo está em um estado de staging ou modificado, o que pode levar a commits duplicados.

## Próximos passos
- Antes de fazer um commit, sempre verifique o histórico do arquivo com `git log -- <arquivo>`.
- Use `git status` para garantir que o arquivo não está em um estado de staging ou modificado.
- Se o arquivo já foi commitado, considere rebase ou merge para resolver conflitos.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
