---
title: "Deploy staging em push na master não tem CI de PR se ci.yml filtra branches: [develop]"
type: concept
created: 2026-11-24
moc: "Metodologia de Projetos"
tags: [ci/cd, github, pr, workflow]
source_inbox: "32af7e00-deploy-staging-em-push-na-master-nao-tem-ci-de-pr-se-ci-yml.md"
tier: "L3"
score: 0.767
provenance: sb-nightly-triage
confidence: low
---

# Deploy staging em push na master não tem CI de PR se ci.yml filtra branches: [develop]

PR develop->master só roda workflows sem filtro de branch (preview). ci/db entram via workflow_call no deploy-staging, depois do merge. Environment é auto-criado vazio na 1a referência do workflow: PR aberto antes da config falha e precisa de gh run rerun.

# Deploy staging em push na master não tem CI de PR se ci.yml filtra branches: [develop]

## Contexto
O problema ocorre quando um PR é criado de uma branch `develop` para a branch `master`. O CI/CD configurado via `ci.yml` filtra as branches, portanto, o workflow associado ao PR não é executado. Isso resulta em um preview do PR sem CI.

## Detalhes
- **Projeto**: outlet_promo-prd06
- **Fonte**: agent

Quando um PR é criado de `develop` para `master`, o workflow associado ao PR não é executado porque o `ci.yml` filtra as branches. O CI/CD executa workflows sem filtro de branch apenas para o preview do PR.

Após o merge, o workflow `deploy-staging` é chamado via `workflow_call`. No entanto, o environment é auto-criado vazio na primeira referência do workflow. Se o PR for aberto antes da configuração correta, o CI/CD falhará e será necessário rerunar a execução do workflow.

## Próximos passos
1. Verificar a configuração de `ci.yml` para garantir que não haja filtros indesejados.
2. Ajustar o workflow `deploy-staging` para criar o environment corretamente.
3. Testar o fluxo completo de PR de `develop` para `master` para garantir que o CI/CD funcione conforme esperado.

## Conexões
- [[Metodologia de Projetos]]
