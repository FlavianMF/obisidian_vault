---
title: "Supabase CLI: env() em campo booleano do config.toml quebra o parse sem a variável"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, feat-prd2-2-auth]
candidate_id: "84caecde"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Supabase CLI: env() em campo booleano do config.toml quebra o parse sem a variável

## Contexto
O problema ocorre no Supabase CLI versão 2.119, onde a configuração de um provedor externo com `enabled = "env(X)"` resulta em um erro de parsing (`CliConfigParseError`) se a variável `X` não estiver definida.

## Detalhes
- **Versão do CLI**: 2.119
- **Problema**: `enabled = "env(X)"` causa `CliConfigParseError` quando `X` não está definido.
- **Solução**: Usar `enabled = true` e configurar `client_id` e `secret` via `env()`. Sem `.env`, o GoTrue recebe o texto literal `env(...)` no `client_id`.

## Próximos passos
- Verificar se a versão do CLI é a mais recente.
- Testar a solução sugerida em um ambiente de desenvolvimento.
- Documentar o problema e a solução para futuras referências.

## Conexões
- [[Design de Interface com Agente]]
