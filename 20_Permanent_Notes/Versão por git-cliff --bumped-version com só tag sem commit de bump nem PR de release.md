---
title: "Versão por git-cliff --bumped-version com só tag, sem commit de bump nem PR de release"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [git, versioning, release, automation]
source_inbox: "88f1542f-versao-por-git-cliff-bumped-version-com-so-tag-sem-commit-de.md"
tier: "L3"
score: 0.69
provenance: sb-nightly-triage
confidence: low
---

# Versão por git-cliff --bumped-version com só tag, sem commit de bump nem PR de release

Push em master roda verify, calcula vX.Y.Z por Conventional Commits, cria tag e Release e faz o deploy no mesmo run com build-name sem o v. Evita release-please e semantic-release.

# Versão por git-cliff --bumped-version com só tag, sem commit de bump nem PR de release

## Contexto
O processo de versão em `outlet_promo` utiliza `git-cliff` para calcular a próxima versão com base em commits seguidos por Conventional Commits. O objetivo é criar uma versão sem o uso de `release-please` ou `semantic-release`, e evitar o segundo merge humano.

## Detalhes
1. **Push em master**: Quando um push é feito para a branch `master`, o pipeline `verify` é acionado.
2. **Cálculo da versão**: A versão `vX.Y.Z` é calculada automaticamente pelo `git-cliff` usando as regras definidas em `cliff.toml`. A versão inicial é `v0.1.0`.
3. **Criação de tag e Release**: O sistema cria uma tag com a versão calculada e gera um Release correspondente.
4. **Deploy**: O deploy é realizado no mesmo run do pipeline, utilizando um `build-name` sem o prefixo `v`.
5. **Binário fixado por SHA-512**: O binário é fixado usando sua SHA-512.
6. **Commit só de docs**: Se um commit contém apenas documentação, ele resulta em uma versão de patch.

## Próximos passos
- Validar a consistência dos resultados do `git-cliff` com as regras de Conventional Commits.
- Testar o pipeline completo para garantir que todos os passos estejam funcionando corretamente.
- Monitorar a qualidade e segurança dos releases gerados.

## Conexões
- [[Design de Interface com Agente]]
