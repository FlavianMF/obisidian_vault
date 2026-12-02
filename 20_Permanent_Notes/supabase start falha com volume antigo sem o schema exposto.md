---
title: "supabase start falha com volume antigo sem o schema exposto"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-cosmic-wombat-0e033100fc43]
candidate_id: "a1fac2fb"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# supabase start falha com volume antigo sem o schema exposto

## Contexto
O volume `supabase_db_<project_id>` é compartilhado entre worktrees. Se o último stop veio de uma árvore sem `api_v1`, o start restaura o backup, o PostgREST não acha `db-schemas=api_v1` e o health check dá 503.

## Detalhes
- **Projeto**: traycer-cosmic-wombat-0e033100fc43
- **Origem**: agent
- **Contagem**: 1
- **Sessões**: 1
- **IDs de Sessão**: fd059e83-af8a-4260-9c36-2db441ef3c27

## Próximos passos
1. Executar `supabase start --ignore-health-check` para ignorar o health check.
2. Executar `supabase db reset` para redefinir o banco de dados.

## Conexões
- [[Design de Interface com Agente]]
