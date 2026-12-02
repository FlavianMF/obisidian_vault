---
title: Handoff de agente cita comando que não existe no master
type: trap
tags: [handoff, command, git, worktrees]
created: 2026-11-09
summary: Handoff citou 'sb web' e targets make sb-web-*; no código real o comando é 'sb review web' e o trabalho vive em worktrees feat/sb-projects não mergeados. Verificar com --help e git worktree list antes de escrever guia.
confidence: low
provenance: sb-nightly-triage
---

# Handoff de agente cita comando que não existe no master

## Contexto
O handoff mencionou o comando `sb web`, mas este comando não existe no master do projeto. O objetivo é identificar a correção correta e garantir que o trabalho esteja sendo realizado em worktrees adequadas.

## Detalhes
- **Comando citado pelo handoff**: `sb web`
- **Targets**: `make sb-web-*`
- **Comando correto no código real**: `sb review web`
- **Localização do trabalho**: `worktrees feat/sb-projects` (não mergeados)

## Próximos passos
1. Verificar o comando correto usando `--help`.
2. Listar as worktrees disponíveis com `git worktree list`.
3. Atualizar a documentação ou guia conforme necessário.
