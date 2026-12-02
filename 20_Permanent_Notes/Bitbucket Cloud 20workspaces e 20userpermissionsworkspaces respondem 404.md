---
title: "Bitbucket Cloud: /2.0/workspaces e /2.0/user/permissions/workspaces respondem 404"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-residencia-cariri-projects-fierce-platypus-4b4176ff7fd5]
candidate_id: "853a381b"
tier: "L1"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Bitbucket Cloud: /2.0/workspaces e /2.0/user/permissions/workspaces respondem 404

## Contexto
Em 2026-10-29, foram realizadas chamadas GET a `/2.0/workspaces`, `/2.0/user/permissions/workspaces` e `/2.0/repositories?role=member` na API do Bitbucket Cloud, resultando em erros 404 'There is no API hosted at this URL'.

## Detalhes
- **URLs afetadas**: `/2.0/workspaces`, `/2.0/user/permissions/workspaces`, `/2.0/repositories?role=member`
- **Método**: GET
- **Resposta**: 404 'There is no API hosted at this URL'
- **Alternativas sugeridas**:
  - Use `GET /2.0/user/workspaces` para listar workspaces.
  - Use `GET /2.0/repositories/{workspace}` para listar repositórios.
- **Autenticação**: API token Atlassian com escopo de Bitbucket funciona em Basic auth com e-mail.

## Próximos passos
- Verificar se há atualizações na documentação do Bitbucket Cloud relacionadas a essas endpoints.
- Testar as alternativas sugeridas para garantir que elas funcionam conforme esperado.

## Conexões
- [[Design de Interface com Agente]]
