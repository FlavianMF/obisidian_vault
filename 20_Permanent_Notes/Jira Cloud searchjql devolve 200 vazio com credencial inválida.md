---
title: "Jira Cloud search/jql devolve 200 vazio com credencial inválida"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-residencia-cariri-projects-fierce-platypus-4b4176ff7fd5]
candidate_id: "c66487dc"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Jira Cloud search/jql devolve 200 vazio com credencial inválida

## Contexto
O problema ocorre quando uma requisição POST para `/rest/api/3/search/jql` é feita com uma autenticação Basic inválida, utilizando um token do Bitbucket em vez do token do Jira. A API responde com um status 200, mas sem resultados, como se o usuário estivesse autenticado como anônimo.

## Detalhes
- **Requisição Inválida**: `POST /rest/api/3/search/jql` com Basic auth inválida (token do Bitbucket).
- **Resposta**: Status 200, body vazio.
- **Efeito Secundário**: Requisição a `/rest/api/3/myself` retorna 401, indicando autenticação não autorizada.
- **Script de Leitura**: Gera relatório vazio sem erro.

## Armadilhas
- **Autenticação Inválida**: Usar o token do Bitbucket em vez do token do Jira.
- **Requisição Anônima**: A API responde como se o usuário estivesse autenticado como anônimo, retornando 0 issues.

## Próximos Passos
- Verificar a autenticação antes de realizar a busca.
- Abortar a busca e gerar erro se `/rest/api/3/myself` não retornar status 200.

## Conexões
- [[Design de Interface com Agente]]
