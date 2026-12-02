---
title: "config.toml do Supabase repete chaves de Auth em várias seções"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo-ev]
candidate_id: "0b004c1f"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# config.toml do Supabase repete chaves de Auth em várias seções

## Contexto
O arquivo `config.toml` do Supabase contém configurações relacionadas à autenticação. No entanto, as chaves `otp_length`, `max_frequency`, `enable_signup` e `enable_confirmations` são repetidas em várias seções: `[auth.email]`, `[auth.sms]` e `[auth.mfa.phone]`.

## Detalhes
Essa repetição pode levar a confusão e erros ao extrair valores de configuração usando scripts como `awk` ou `grep`. Por exemplo, um script que busca apenas por `otp_length` em `[auth.email]` pode obter o valor correto, mas um script que busca por `otp_length` sem especificar a seção pode pegar o valor errado.

## Próximos passos
- Revisar o arquivo `config.toml` para garantir que as chaves estejam corretamente organizadas.
- Atualizar scripts existentes para ler valores de configuração por seção, evitando erros.
- Documentar a estrutura do arquivo `config.toml` para facilitar a manutenção e evitar futuros problemas.

## Conexões
- [[Design de Interface com Agente]]
