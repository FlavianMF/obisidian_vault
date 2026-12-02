---
title: Gate de deploy por variável de repo DEPLOY_ENABLED
type: pattern
tags: [deploy, ci, db, firebase, supabase, flv]
created: 2026-11-09
summary: Jobs de preview/staging/prod/ios com if: vars.DEPLOY_ENABLED == 'true' deixam repo-base validar ci+db sem criar ambientes Firebase/Supabase; wizard liga a variável no fim.
confidence: low
provenance: sb-nightly-triage
---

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
