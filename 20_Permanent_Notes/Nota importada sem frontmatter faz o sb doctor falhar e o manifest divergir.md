---
title: "Nota importada sem frontmatter faz o sb doctor falhar e o manifest divergir"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, autobuild-harness-tokens-vault]
candidate_id: "92ede33a"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Nota importada sem frontmatter faz o sb doctor falhar e o manifest divergir

# Contexto

Notas importadas do Keep e do Copilot não contêm os campos `title`, `type` e `created`, o que causa problemas no funcionamento do Second Brain (SB). O SB Doctor acusa `manifest-drift` se esses campos não estiverem presentes.

# Detalhes

- **Projeto**: autobuild-harness-tokens-vault
- **Fonte**: agent
- **Contagem**: 1
- **Sessões**: 1
- **IDs de Sessão**: [7c6c76f8-fc50-4c2a-82dd-69a213b115bf]

# Próximos passos

Para resolver o problema, é necessário corrigir as notas adicionando os campos `title`, `type` e `created`. Após a correção, deve-se rodar o script `generate_manifests.py` para garantir que o manifest esteja atualizado.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
