---
title: ".gitignore com skills/ ignora README novo em agents/skills"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, feat-agent-flows-t7-followups]
candidate_id: "b89ad762"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# .gitignore com skills/ ignora README novo em agents/skills

## Contexto
O projeto `feat-agent-flows-t7-followups` utiliza um `.gitignore` na raiz que inclui a entrada `skills/`. Isso resulta em arquivos novos criados dentro do diretório `agents/skills/` não sendo rastreados pelo Git.

## Detalhes
- **Arquivo .gitignore**: A linha `skills/` no `.gitignore` da raiz.
- **Problema**: Arquivos novos em `agents/skills/` não são incluídos no `git add -A`.
- **Solução**: Use o comando `git add -f` para forçar o rastreamento dos arquivos.
- **Observação**: Os arquivos já rastreados dentro de `skills/` continuam sendo normalmente rastreados.

## Próximos passos
- Verificar se há outros diretórios que também precisam ser incluídos no `.gitignore`.
- Documentar o uso do `git add -f` para evitar problemas futuros.

## Conexões
- [[Design de Interface com Agente]]
