---
title: "Supabase OAuth 2.1 server ainda beta e sem CIMD confirmado"
type: concept
created: 2026-11-24
moc: "Metodologia de Projetos"
tags: [supabase, oauth2.1, cimd, resource, iss, oidc, rpc, mcp]
source_inbox: "e198581d-supabase-oauth-2-1-server-ainda-beta-e-sem-cimd-confirmado.md"
tier: "L3"
score: 0.71
provenance: sb-nightly-triage
confidence: low
---

# Supabase OAuth 2.1 server ainda beta e sem CIMD confirmado

Em out/2026 o servidor OAuth 2.1 do Supabase Auth segue em public beta: tem PKCE, DCR e discovery, mas as docs não confirmam CIMD, parâmetro resource (RFC 8707) nem iss (RFC 9207), que a spec MCP 2026-07-28 e o ChatGPT exigem/preferem. Scopes só OIDC; plano de assinatura precisa ser checado na RPC. Para MCP autenticado de consumidor, esperar GA ou validar antes.

# Supabase OAuth 2.1 server ainda beta e sem CIMD confirmado

## Contexto
O servidor OAuth 2.1 do Supabase Auth está em public beta desde out/2026. A implementação inclui PKCE, DCR e discovery, mas não confirma a existência de parâmetros necessários para MCP (RFC 8707) e OIDC (RFC 9207), como CIMD, resource e iss.

## Detalhes
- **PKCE**: Presente.
- **DCR**: Presente.
- **Discovery**: Presente.
- **CIMD**: Não confirmado.
- **Resource (RFC 8707)**: Não confirmado.
- **ISS (RFC 9207)**: Não confirmado.
- **Scopes**: Limitados a OIDC.
- **Plano de assinatura**: Precisa ser verificado na RPC.

## Próximos passos
- Esperar o GA do Supabase OAuth 2.1.
- Validar manualmente os parâmetros CIMD, resource e iss se o GA não for imediato.
- Verificar o plano de assinatura na RPC.

## Conexões
- [[Metodologia de Projetos]]
