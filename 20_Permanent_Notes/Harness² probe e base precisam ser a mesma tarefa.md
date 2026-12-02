---
title: "Harness²: probe e base precisam ser a mesma tarefa"
type: concept
created: 2026-11-20
moc: "Design de Interface com Agente"
tags: [harness, agent, contrato, sprint]
source_inbox: "557ef532-harness2-probe-e-base-precisam-ser-a-mesma-tarefa.md"
tier: "L3"
score: 0.86
provenance: sb-nightly-triage
confidence: low
---

# Harness²: probe e base precisam ser a mesma tarefa

No Harness², base, probes e finais chamam execute() com o mesmo task_id e o mesmo task.md. Um probe sobre outra tarefa (ex.: sprint N+1) invalida o contraste. Para agentes caros, use como tarefa uma fatia barata (proposta de contrato), a base por replay do gravado, e o probe no sha base do sprint, com leak_globs.

# Harness²: probe e base precisam ser a mesma tarefa

## Contexto
No Harness², é crucial que a tarefa chamada por `execute()` seja a mesma tanto na base quanto nos probes. Caso contrário, o contraste entre as execuções pode ser invalidado.

## Detalhes
- **Base**: Executa a tarefa com o mesmo `task_id` e `task.md`.
- **Probes**: Deve se concentrar na mesma tarefa para manter a consistência.
- **Finais**: Também chamam `execute()` com o mesmo `task_id` e `task.md`.

## Armadilhas
- **Probe sobre outra tarefa (ex.: sprint N+1)**: Isso invalida o contraste entre as execuções.

## Próximos passos
- Para agentes caros, considerar usar uma fatia barata (proposta de contrato) como tarefa.
- Utilizar replay do gravado para a base.
- Executar o probe no sha base do sprint, com leak_globs.

## Conexões
- [[Design de Interface com Agente]]
