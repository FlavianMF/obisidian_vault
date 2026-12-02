---
title: "Comandos do ECC supõem main como branch base"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-cosmic-wombat-0e033100fc43]
candidate_id: "a428743f"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Comandos do ECC supõem main como branch base

## Contexto
No projeto `traycer-cosmic-wombat-0e033100fc43`, há uma prática de usar o branch `main` como base padrão para criação de branches e pull requests (PRs). No entanto, em repositórios onde `develop` é o branch principal para PRs (com `master` sendo o branch de produção), isso pode levar a confusão.

## Detalhes
- **prp-implement.md:85**: Cria um novo branch a partir do branch `main`.
- **pr.md:3 e prp-pr.md:3**: Usam o branch `main` como base padrão para as PRs.
- **Recomendação**: Em repositórios com `develop` como branch principal, é recomendado usar `git-ops` com o comando `gh pr create --base develop`, em vez dos comandos do ECC.

## Próximos passos
1. Atualizar as instruções de criação de branches e PRs para refletir a recomendação acima.
2. Realizar uma revisão das PRs existentes para garantir que elas estejam sendo criadas a partir do branch correto.
3. Treinar os membros da equipe sobre a importância de usar o branch `develop` como base para PRs em repositórios com essa configuração.

## Conexões
- [[Design de Interface com Agente]]
