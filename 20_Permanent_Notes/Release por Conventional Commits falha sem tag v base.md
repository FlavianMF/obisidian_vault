---
title: "Release por Conventional Commits falha sem tag v* base"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, feat-agent-flows-pilot]
candidate_id: "4db7729a"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Release por Conventional Commits falha sem tag v* base

## Contexto
O script `next-version.sh` é usado para determinar a próxima versão do projeto com base em commits seguidos por convenções específicas. Quando o workflow de release é disparado no push à branch `master`, ocorre um erro porque não há uma tag `v*` associada ao commit base.

## Detalhes
- **Projeto**: feat-agent-flows-pilot
- **Fonte**: agent
- **Erro**: next-version.sh sai com erro quando não há tag v*.
- **Workflow**: O workflow de release falha no push à master.

## Próximos passos
1. Criar uma tag `v1.0.0` em um commit base do projeto.
2. Publicar a tag `v1.0.0`.
3. Verificar se o workflow de release funciona corretamente após a criação da tag.

## Conexões
- [[Design de Interface com Agente]]
