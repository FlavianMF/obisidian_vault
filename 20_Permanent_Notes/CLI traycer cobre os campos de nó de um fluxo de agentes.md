---
title: "CLI traycer cobre os campos de nó de um fluxo de agentes"
type: concept
created: 2026-11-13
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [cli, traycer, agent, task, monitoring]
source_inbox: "49863af4-cli-traycer-cobre-os-campos-de-no-de-um-fluxo-de-agentes.md"
tier: "L3"
score: 0.647
provenance: sb-nightly-triage
confidence: low
---

# CLI traycer cobre os campos de nó de um fluxo de agentes

traycer task create e traycer agent create aceitam --harness --model --reasoning-effort --profile --cwd; agent send/monitor/transcript usam TRAYCER_AGENT_ID e TRAYCER_EPIC_ID do ambiente. Não há flag para escolher o Task, então criar filhos num Task existente a partir de um servidor externo precisa de teste antes de depender disso.

# CLI traycer cobre os campos de nó de um fluxo de agentes

## Contexto
O comando `traycer task create` e `traycer agent create` permitem a criação de tarefas e agentes com várias opções de configuração. Os agentes podem ser monitorados e transmitidos usando variáveis de ambiente.

## Detalhes
- **task create**: Aceita opções como `--harness`, `--model`, `--reasoning-effort`, `--profile`, e `--cwd`.
- **agent create**: Também aceita as mesmas opções.
- **agent send/monitor/transcript**: Utilizam as variáveis de ambiente `TRAYCER_AGENT_ID` e `TRAYCER_EPIC_ID`.

## Armadilhas
- Não há flag para escolher o Task ao criar agentes. Isso pode levar a problemas se não for cuidadosamente gerenciado.
- A criação de filhos num Task existente a partir de um servidor externo requer testes adicionais.

## Próximos passos
- Realizar testes adicionais para garantir que a criação de agentes em Tasks existentes funcione corretamente.
- Documentar as limitações e considerações ao usar variáveis de ambiente para identificar agentes.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
