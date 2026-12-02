---
title: "Supabase API-first: PostgREST expõe só schema api_v1"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [supabase, postgrest, security, api-first, mcp, min_app_version]
source_inbox: "e571b245-supabase-api-first-postgrest-expoe-so-schema-api-v1.md"
tier: "L3"
score: 0.907
provenance: sb-nightly-triage
confidence: low
---

# Supabase API-first: PostgREST expõe só schema api_v1

Para reaproveitar regra de negócio entre app, painel, MCP e API: expor no PostgREST só o schema api_v1 (funções e views security_invoker), tabelas fora da superfície, client sem escrita direta em tabela, Edge Function só para serviço externo e fachada /v1 de canais externos; tool MCP vira wrapper fino da RPC com o JWT do usuário. Quebra de contrato vira api_v2; min_app_version força update.

# Supabase API-first: PostgREST expõe só schema api_v1

## Contexto
O projeto `outlet_promo` busca reaproveitar regras de negócio entre diferentes componentes, incluindo app, painel, MCP (Microservices Control Plane) e API. A ideia é expor no PostgREST apenas o schema `api_v1`, que inclui funções e views com segurança (`security_invoker`). Tabelas fora da superfície são ocultas, e o cliente não tem permissão direta de escrita em tabelas. Edge Functions serão usadas exclusivamente para serviços externos, e uma fachada `/v1` será criada para canais externos.

## Detalhes
- **PostgREST**: Configuração para expor apenas o schema `api_v1`.
- **Funções e Views**: Utilização de funções e views com segurança (`security_invoker`) para regras de negócio.
- **Tabelas Ocultas**: Tabelas não visíveis para o cliente, garantindo encapsulamento.
- **Cliente Sem Escrita Direta**: Evita que o cliente tenha permissão direta de escrita em tabelas.
- **Edge Functions**: Utilizado exclusivamente para serviços externos.
- **Fachada `/v1`**: Interface para canais externos.
- **Tool MCP**: Wrapper fino da RPC com o JWT do usuário, facilitando a integração.

## Próximos Passos
- Implementar a configuração do PostgREST para expor apenas o schema `api_v1`.
- Desenvolver funções e views com segurança (`security_invoker`).
- Ocultar tabelas não desejadas.
- Criar Edge Functions para serviços externos.
- Implementar a fachada `/v1` para canais externos.
- Desenvolver o tool MCP como wrapper fino da RPC com o JWT do usuário.
- Testar a integração e validar as regras de negócio.

## Conexões
- [[Design de Interface com Agente]]
