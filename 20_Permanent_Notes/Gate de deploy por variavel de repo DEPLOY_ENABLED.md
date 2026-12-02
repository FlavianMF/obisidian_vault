---
title: "Gate de deploy por variavel de repo DEPLOY_ENABLED"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, flv]
candidate_id: "23e14bad"
tier: "L3"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Gate de deploy por variavel de repo DEPLOY_ENABLED

# Gate de deploy por variável de repo DEPLOY_ENABLED

## Contexto
O projeto FLV utiliza jobs de CI/CD para diferentes ambientes (preview, staging, prod, ios). Para evitar a criação desnecessária de ambientes Firebase e Supabase, esses jobs contêm uma verificação condicional que depende da variável de ambiente `DEPLOY_ENABLED`.

## Detalhes
- **Ambientes afetados**: preview, staging, prod, ios.
- **Verificação condicional**: O job só executa se `vars.DEPLOY_ENABLED` for igual a `'true'`.
- **Processo**:
  1. O job de CI/CD valida o código e a base de dados.
  2. Se `DEPLOY_ENABLED` não estiver ativado, o job termina sem criar ambientes Firebase ou Supabase.
  3. Um wizard é responsável por ativar a variável `DEPLOY_ENABLED` no final do processo.

## Próximos passos
- Validar a implementação da verificação condicional em todos os jobs relevantes.
- Testar o fluxo completo, desde a criação de um pull request até a ativação da variável `DEPLOY_ENABLED`.
- Documentar o processo para futuras referências.

## Conexões
- [[Design de Interface com Agente]]
