---
title: "Integrar Traycer a harness externo via CLI traycer"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, harness2]
candidate_id: "2601ea89"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Integrar Traycer a harness externo via CLI traycer

## Contexto
As ferramentas MCP traycer_* só existem dentro de sessão de agente. Código externo deve usar o CLI para interagir com o sistema.

## Detalhes
Para integrar Traycer a um harness externo via CLI, seguir os seguintes passos:

1. **Criar uma tarefa**: Utilize o comando `task create --idempotency-key` para criar uma nova tarefa.
2. **Criar ou enviar agente**: Use `agent create|send --expect-reply|transcript` para criar ou enviar um agente e esperar uma resposta.
3. **Monitorar a tarefa**: Utilize o comando `monitor, --json` para monitorar o progresso da tarefa em formato JSON.

## Próximos passos
- Validar o uso do CLI Traycer fora de sessão de agente.
- Codificar a integração com base nos passos acima.

## Conexões
- [[Design de Interface com Agente]]
