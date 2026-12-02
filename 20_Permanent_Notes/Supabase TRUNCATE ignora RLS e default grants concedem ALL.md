---
title: "Supabase: TRUNCATE ignora RLS e default grants concedem ALL"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [supabase, rls, grants, security]
source_inbox: "ea0ad191-supabase-truncate-ignora-rls-e-default-grants-concedem-all.md"
tier: "L3"
score: 0.98
provenance: sb-nightly-triage
confidence: low
---

# Supabase: TRUNCATE ignora RLS e default grants concedem ALL

anon/authenticated recebem ALL (inclui TRUNCATE) em tabelas novas de public; TRUNCATE não passa por RLS. Em toda tabela: revoke all from anon, authenticated e grant explícito só de select/insert/update/delete.

# Supabase: TRUNCATE ignora RLS e default grants concedem ALL

## Contexto
No projeto `outlet_promo`, foi identificado um problema relacionado à segurança em tabelas do Supabase. Especificamente, foi observado que o comando `TRUNCATE` não está passando pela Restricção de Lista de Permissões (RLS) e que os padrões de concessão de permissões concedem `ALL` a usuários `anon` e `authenticated`.

## Detalhes
- **Projeto**: outlet_promo
- **Fonte**: agent
- **Resumo**: anon/authenticated recebem ALL (inclui TRUNCATE) em tabelas novas de public; TRUNCATE não passa por RLS. Em toda tabela: revoke all from anon, authenticated e grant explícito só de select/insert/update/delete.

## Armadilhas
- **RLS desconsiderado**: O comando `TRUNCATE` não está sujeito à Restricção de Lista de Permissões (RLS), o que pode levar a perdas de dados indesejadas.
- **Permissões padrão**: As tabelas novas em `public` têm permissões padrão concedendo `ALL` a `anon` e `authenticated`, o que pode ser um risco de segurança.

## Próximos passos
- Revisar as políticas de RLS para garantir que todas as operações, incluindo `TRUNCATE`, estejam sujeitas a restrições.
- Revogar permissões padrão de `ALL` para `anon` e `authenticated` em tabelas novas.
- Implementar concessões explícitas de permissões para `select`, `insert`, `update`, e `delete` apenas para usuários autorizados.

## Conexões
- [[Design de Interface com Agente]]
