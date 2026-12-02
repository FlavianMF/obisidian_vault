---
title: "Shell do Traycer não herda TRAYCER_EPIC_ID e TRAYCER_AGENT_ID"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-stellar-beaver-475de3cf1b9e]
candidate_id: "a5bd60d7"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Shell do Traycer não herda TRAYCER_EPIC_ID e TRAYCER_AGENT_ID

## Contexto
O problema ocorre quando o shell do Traycer não herda as variáveis de ambiente `TRAYCER_EPIC_ID` e `TRAYCER_AGENT_ID`. Isso resulta em falhas ao executar o comando `make flow-serve`, que indica a falta de essas variáveis de ambiente.

## Detalhes
- **Projeto**: traycer-stellar-beaver-475de3cf1b9e
- **Origem**: agent
- **Contagem**: 1
- **Sessões**: 1
- **IDs de Sessão**: [554c1b88-e85f-49df-9a35-9316970ffd16]

## Armadilhas
- **Porta ocupada**: Outro servidor pode estar utilizando a porta que o Traycer tenta usar, causando falha na subida do serviço. Verifique com o comando `ss -ltnp`.

## Próximos passos
- Exportar as variáveis de ambiente no próprio comando `make flow-serve`, por exemplo: `TRAYCER_EPIC_ID=123 TRAYCER_AGENT_ID=456 make flow-serve`.
- Verificar se a porta está disponível antes de iniciar o serviço.

## Conexões
- [[Design de Interface com Agente]]
