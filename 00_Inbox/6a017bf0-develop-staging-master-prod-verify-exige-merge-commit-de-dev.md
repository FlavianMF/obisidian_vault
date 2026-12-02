---
title: Develop = Staging, Master = Prod; Verify Exige Merge Commit de Develop com Job Staging Verde
type: decision
tags: [outlet_promo, ci_cd]
created: 2026-11-09
summary: Merge develop->master é a única aprovação. verify confere 2º pai (ou SHA) com job staging success em deploy-staging.yml.
confidence: low
provenance: sb-nightly-triage
---

# Develop = Staging, Master = Prod; Verify Exige Merge Commit de Develop com Job Staging Verde

## Contexto
A estratégia de versionamento e integração contínua (CI/CD) para o projeto `outlet_promo` envolve a divisão entre branches `develop` e `master`. O objetivo é garantir que as mudanças em `develop` sejam testadas adequadamente antes de serem promovidas para `master`, que representa a versão de produção.

## Detalhes
- **Merge develop->master**: Este é o único ponto de aprovação para promover mudanças de desenvolvimento para produção.
- **Verify**: O processo de verificação (`verify`) requer que o merge commit de `develop` tenha um job de staging verde em `deploy-staging.yml`. O SHA do merge commit deve ser comparado com o SHA do segundo pai (ou seja, o commit imediatamente anterior) para garantir que a integração foi bem-sucedida.
- **Squash/Rebase**: Se o squash/rebase falhar, é necessário criar um merge commit. Isso garante que a integração seja explicitamente documentada e verificada.
- **CI e DB**: O CI (Controle de Integração) e o DB (Controle de Banco de Dados) são gerenciados via workflows chamados `workflow_call`, sem push próprio, para evitar execuções duplicadas.

## Próximos Passos
- Revisar a documentação atualizada sobre as práticas de CI/CD no projeto `outlet_promo`.
- Verificar se todos os membros da equipe estão cientes das novas regras de integração.
- Testar o processo de merge e verificação em um ambiente de desenvolvimento para garantir que tudo funcione conforme esperado.
