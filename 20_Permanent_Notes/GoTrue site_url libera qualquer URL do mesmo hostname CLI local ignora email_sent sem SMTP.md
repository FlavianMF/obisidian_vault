---
title: "GoTrue: site_url libera qualquer URL do mesmo hostname; CLI local ignora email_sent sem SMTP"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, feat-prd2-2-auth]
candidate_id: "1eebc35c"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# GoTrue: site_url libera qualquer URL do mesmo hostname; CLI local ignora email_sent sem SMTP

## Contexto
O problema descrito envolve a função `isRedirectURLValid` do GoTrue, que aceita qualquer porta e caminho com o hostname do `site_url`, além de uma lista específica. Além disso, o Supabase CLI local não envia o valor de `email_sent` corretamente se não estiver configurado com SMTP.

## Detalhes
- **isRedirectURLValid**: Aceita qualquer porta e caminho com o hostname do `site_url`, além da lista especificada.
- **Supabase CLI**: Sem a configuração `[auth.email.smtp]`, o CLI local entrega `GOTRUE_RATE_LIMIT_EMAIL_SENT=360000` ao Auth local.
- **Resolução**: Prove `email_sent` pelo `config.toml` ou configure SMTP real.

## Próximos passos
1. Verificar a configuração do `site_url` e ajustar conforme necessário.
2. Configurar SMTP no Supabase CLI para evitar o limite de taxa de emails.
3. Provar o valor de `email_sent` pelo `config.toml`.

## Conexões
- [[Design de Interface com Agente]]
