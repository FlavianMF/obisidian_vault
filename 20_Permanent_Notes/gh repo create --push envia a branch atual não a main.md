---
title: "gh repo create --push envia a branch atual, não a main"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, chore-flows-extraction-planning-5efe85b52dc2]
candidate_id: "377d5ac7"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# gh repo create --push envia a branch atual, não a main

## Contexto
Quando se usa o comando `gh repo create --push` em um repositório local com uma branch de feature checada, ele publica essa branch em vez da branch `main`. Isso pode levar a confusão e problemas de integração.

## Detalhes
- **Comando**: `gh repo create --source . --push`
- **Efeito**: Publica a branch atual no repositório remoto.
- **Recomendação**: Antes de usar o comando, certifique-se de que você está na branch `main` e que a branch atual é uma feature branch. Realize um `git checkout main` seguido de `git merge --ff-only` para garantir que a branch `main` esteja atualizada.

## Próximos passos
- Verificar o commit antes do push, especialmente se o comando `gh repo create --push` foi usado.
- Adicionar regras no prompt para evitar o uso incorreto do comando.

## Conexões
- [[Design de Interface com Agente]]
