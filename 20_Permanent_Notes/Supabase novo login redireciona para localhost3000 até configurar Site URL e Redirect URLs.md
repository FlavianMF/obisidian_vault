---
title: "Supabase novo: login redireciona para localhost:3000 até configurar Site URL e Redirect URLs"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [supabase, authentication, redirect, site-url]
source_inbox: "1de21918-supabase-novo-login-redireciona-para-localhost-3000-ate-conf.md"
tier: "L3"
score: 0.947
provenance: sb-nightly-triage
confidence: low
---

# Supabase novo: login redireciona para localhost:3000 até configurar Site URL e Redirect URLs

Projeto novo vem com Site URL http://localhost:3000. redirect_to fora da lista de Redirect URLs cai no Site URL. Configurar Authentication > URL Configuration por ambiente (incluindo admin e curingas de preview) e pedir novo e-mail.

# Supabase novo: login redireciona para localhost:3000 até configurar Site URL e Redirect URLs

## Contexto
O projeto `outlet_promo` está utilizando o Supabase para autenticação. No entanto, após a criação do projeto, o login redireciona para `http://localhost:3000`, mesmo que o usuário tenha configurado um `redirect_to` diferente.

## Detalhes
- **Site URL**: Configurado como `http://localhost:3000`.
- **Redirect URLs**: Apenas `http://localhost:3000` está listado.
- **Problema**: Quando um usuário tenta redirecionar para uma URL que não está na lista de Redirect URLs, o Supabase redireciona para o Site URL.

## Próximos passos
1. Acessar a configuração de autenticação no Supabase.
2. Navegar até `Authentication > URL Configuration`.
3. Adicionar os ambientes desejados (incluindo admin e curingas de preview) à lista de Redirect URLs.
4. Solicitar um novo e-mail para confirmar as alterações.

Se o problema persistir, verificar se há alguma restrição de segurança ou configuração adicional que possa estar causando o redirecionamento.

## Conexões
- [[Design de Interface com Agente]]
