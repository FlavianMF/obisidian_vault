---
title: "traycer_create_agent sem profileId pode cair na conta ambient"
type: concept
created: 2026-11-13
moc: "Design de Interface com Agente"
tags: [deck-engine, agent, rate-limit]
source_inbox: "ac25ef40-traycer-create-agent-sem-profileid-pode-cair-na-conta-ambien.md"
tier: "L3"
score: 0.807
provenance: sb-nightly-triage
confidence: low
---

# traycer_create_agent sem profileId pode cair na conta ambient

No autobuild do deck-engine, o Evaluator criado sem profileId nasceu no perfil ambient (Pro, 5h em 100%) e bateu rate limit, enquanto o Generator caiu no perfil fit. Passe profileId explícito ao criar filhos e confira com traycer_list_agents.

# traycer_create_agent sem profileId pode cair na conta ambient

## Contexto
No autobuild do deck-engine, foi observado que o Evaluator criado sem `profileId` nasceu no perfil ambient (Pro, 5h em 100%) e bateu rate limit. O Generator, por outro lado, caiu no perfil fit.

## Detalhes
- **Projeto**: deck-engine
- **Fonte**: agent
- **Ocorrências**: 1
- **Sessões**: 1
- **ID da Sessão**: b44bc788-633b-47f6-8bc6-04a972be355c

## Próximos passos
- Passe `profileId` explícito ao criar filhos.
- Confira com `traycer_list_agents`.

## Conexões
- [[Design de Interface com Agente]]
