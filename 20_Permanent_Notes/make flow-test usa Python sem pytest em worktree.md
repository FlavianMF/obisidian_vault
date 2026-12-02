---
title: "make flow-test usa Python sem pytest em worktree"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-mvp4-5]
candidate_id: "f9116777"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# make flow-test usa Python sem pytest em worktree

## Contexto
O alvo `flow-test` chama o Python do harness2 (PYTHON do Makefile), que não tem pytest. Em worktree com `.venv` próprio, o comando correto é `.venv/bin/python -m pytest -q`.

## Detalhes
- **Project**: traycer-mvp4-5
- **Source**: agent
- **Count**: 1
- **Sessions**: 1
- **Session IDs**: d7e34bc4-3561-4992-bf94-a10a0d475a5b

## Próximos passos
- Verificar se o `.venv` está sendo corretamente criado e ativado.
- Atualizar o Makefile para usar o Python do `.venv` ao invés de `PYTHON`.
- Adicionar um passo no relatório de implementação para incluir a criação e ativação do `.venv`.

## Conexões
- [[Design de Interface com Agente]]
