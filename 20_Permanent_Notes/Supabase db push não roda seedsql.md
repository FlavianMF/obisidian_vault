---
title: "Supabase: db push não roda seed.sql"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [supabase, migration, seed, idempotency]
source_inbox: "642485c4-supabase-db-push-nao-roda-seed-sql.md"
tier: "L3"
score: 0.887
provenance: sb-nightly-triage
confidence: low
---

# Supabase: db push não roda seed.sql

Dados obrigatórios em staging/prod devem ir em migration idempotente; seed.sql só roda em db reset/start local.

# Supabase: db push não roda seed.sql

## Contexto
O problema ocorre quando se usa o comando `db push` no Supabase, que não executa o arquivo `seed.sql`. Isso resulta em dados obrigatórios, como outlets piloto e feature flags, não sendo atualizados em ambientes de staging e produção.

## Detalhes
- **Problema**: O comando `db push` não executa o `seed.sql`.
- **Consequência**: Dados essenciais não são atualizados em staging/prod.
- **Solução**: Os dados obrigatórios devem ser gerenciados via migrações idempotentes (usando `on conflict do nothing`). O `seed.sql` deve ser executado apenas em ambientes locais através de comandos como `db reset/start`.

## Próximos passos
- Verificar se as migrações idempotentes estão corretamente configuradas.
- Testar o comando `db reset/start` localmente para garantir que o `seed.sql` seja executado.
- Documentar o processo de atualização de dados em staging/prod.

## Conexões
- [[Design de Interface com Agente]]
