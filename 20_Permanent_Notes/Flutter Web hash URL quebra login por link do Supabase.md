---
title: "Flutter Web hash URL quebra login por link do Supabase"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [flutter, web, supabase, authentication]
source_inbox: "13dad257-flutter-web-hash-url-quebra-login-por-link-do-supabase.md"
tier: "L3"
score: 0.92
provenance: sb-nightly-triage
confidence: low
---

# Flutter Web hash URL quebra login por link do Supabase

Estratégia hash (/#/rota) colide com o fragmento #access_token do e-mail de convite (fluxo implícito). Use usePathUrlStrategy() no app Web. Magic link PKCE só funciona no mesmo navegador (verificador fica no localStorage).

# Flutter Web hash URL quebra login por link do Supabase

## Contexto
O problema ocorre quando se usa a estratégia de URL hash (`/#/rota`) em um aplicativo Flutter Web, o que colide com o fragmento `#access_token` presente nos e-mails de convite do Supabase (fluxo implícito). Isso resulta em conflitos ao tentar autenticar o usuário.

## Detalhes
- **Estratégia hash**: A estratégia de URL hash é usada para navegação SPA (Single Page Application), onde as URLs são gerenciadas internamente pelo aplicativo.
- **Fragmento `#access_token`**: Supabase usa esse fragmento para passar o token de acesso no e-mail de convite, que é parte do fluxo implícito de autenticação.
- **Problema**: Quando ambos os fragmentos colidem, a autenticação pelo link do Supabase falha.

## Armadilhas
- **Colisão de fragmentos**: A colisão entre `/#/rota` e `#access_token` pode levar a problemas na autenticação.
- **Magic link PKCE**: Este método só funciona no mesmo navegador, pois o verificador do token fica armazenado no `localStorage`.

## Próximos passos
- Implementar `usePathUrlStrategy()` no aplicativo Flutter Web para evitar a colisão de fragmentos.
- Testar a autenticação pelo link do Supabase após a implementação.
- Considerar o uso de outro método de autenticação que não seja baseado em fragmentos URL.

## Conexões
- [[Design de Interface com Agente]]
