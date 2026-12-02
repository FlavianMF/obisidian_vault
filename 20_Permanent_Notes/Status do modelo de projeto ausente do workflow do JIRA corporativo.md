---
title: "Status do modelo de projeto ausente do workflow do JIRA corporativo"
type: trap
created: 2026-11-21
moc: "Metodologia de Projetos"
tags: [trap, traycer-residencia-cariri-projects-fierce-platypus-4b4176ff7fd5]
candidate_id: "18bcb738"
tier: "L1"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Status do modelo de projeto ausente do workflow do JIRA corporativo

## Contexto
O modelo dos projetos CR* previa o status 'Aguardando empresa', mas o JIRA do FIT usa o workflow corporativo em inglês (Open, In Progress, Code Review, ..., Done, Cancelled). A JQL status = 'Aguardando empresa' volta vazia sem erro, e a ata gerada mostra 'Aguardando empresa: Nenhuma' sempre.

## Detalhes
- **Workflow do JIRA**: Open, In Progress, Code Review, ..., Done, Cancelled
- **JQL**: status = 'Aguardando empresa'
- **Resposta da JQL**: Vazia sem erro
- **Ata gerada**: 'Aguardando empresa: Nenhuma'

## Próximos passos
1. Listar os statuses disponíveis no projeto usando a API JIRA: `/rest/api/3/project/<KEY>/statuses`
2. Mapear os statuses do workflow corporativo em inglês para o modelo de projetos CR*.
3. Atualizar a JQL para refletir os novos status mapeados.

## Conexões
- [[Metodologia de Projetos]]
