---
title: "PostgREST 404 em /rest/v1/<tabela> após db push: tabela existe mas schema cache velho"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [postgrest, rls, schema_cache]
source_inbox: "9b414191-postgrest-404-em-rest-v1-tabela-apos-db-push-tabela-existe-m.md"
tier: "L3"
score: 0.96
provenance: sb-nightly-triage
confidence: low
---

# PostgREST 404 em /rest/v1/<tabela> após db push: tabela existe mas schema cache velho

Tabela existente com RLS devolve 200 [] para usuário sem linha; 404 indica tabela ausente ou cache de schema do PostgREST desatualizado. Validar por psql (to_regclass, pg_policies, schema_migrations) e rodar notify pgrst, 'reload schema'. Bootstrap do admin só depois das migrations.

# PostgREST 404 em /rest/v1/<tabela> após db push: tabela existe mas schema cache velho

## Contexto
O problema ocorre quando uma tabela existente no banco de dados é acessada via PostgREST, retornando um erro 404. Este erro pode ser causado por um cache desatualizado do schema no PostgREST.

## Detalhes
- **Tabela**: A tabela em questão existe no banco de dados.
- **RLS**: O acesso à tabela é controlado por Row Level Security (RLS).
- **Erro**: Quando um usuário sem permissão para a linha acessa a tabela, o PostgREST retorna 200 []. Quando o usuário tenta acessar a tabela diretamente, retorna 404.
- **Causa**: O cache de schema do PostgREST está desatualizado, não refletindo as alterações recentes no banco de dados.

## Armadilhas
- **Cache Desatualizado**: O cache de schema do PostgREST pode não ser atualizado após as migrações ou alterações no banco de dados.
- **Permissões RLS**: O usuário pode não ter permissão para a linha, mas o PostgREST ainda pode retornar 404.

## Próximos Passos
1. **Validação no psql**:
   - Verificar se a tabela existe: `SELECT to_regclass('schema.table_name')`
   - Verificar as políticas RLS: `SELECT * FROM pg_policies WHERE tablename = 'table_name'`
   - Verificar as migrações recentes: `SELECT * FROM schema_migrations`

2. **Recarregar o Schema no PostgREST**:
   - Notificar o PostgREST para recarregar o schema: `notify pgrst, 'reload schema'`

3. **Bootstrap do Admin**:
   - Realizar o bootstrap do admin após as migrações.

## Conexões
- [[Design de Interface com Agente]]
