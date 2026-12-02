---
title: "Supabase local limita e-mail a 2 por hora"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [supabase, email, rate_limit, outlet_promo]
source_inbox: "b4bb9f51-supabase-local-limita-e-mail-a-2-por-hora.md"
tier: "L2"
score: 0.767
provenance: sb-nightly-triage
confidence: low
---

# Supabase local limita e-mail a 2 por hora

config.toml [auth.rate_limit] email_sent = 2 conta login e convites; teste manual de auth para no 3º e-mail. Subir só no local.

# Supabase local limita e-mail a 2 por hora

## Contexto
O projeto `outlet_promo` enfrenta um problema onde o Supabase local limita o envio de e-mails a 2 por hora, contando tanto logins quanto convites.

## Detalhes
- **config.toml**: A configuração `[auth.rate_limit]` limita o número de e-mails enviados (`email_sent`) a 2 por hora.
- **Teste manual**: É necessário realizar um teste manual para verificar se o sistema rejeita o envio do terceiro e-mail.
- **Ação**: O ajuste deve ser feito apenas no ambiente local.

## Próximos passos
1. Realizar o teste manual de autenticação para confirmar o comportamento atual.
2. Ajustar a configuração `[auth.rate_limit]` no `config.toml`.
3. Subir as alterações apenas para o ambiente local.

## Conexões
- [[Design de Interface com Agente]]
