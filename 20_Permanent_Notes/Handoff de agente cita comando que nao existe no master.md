---
title: "Handoff de agente cita comando que nao existe no master"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, feat-sb-projects]
candidate_id: "4a44ed54"
tier: "L3"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Handoff de agente cita comando que nao existe no master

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

## Conexões
- [[Design de Interface com Agente]]
