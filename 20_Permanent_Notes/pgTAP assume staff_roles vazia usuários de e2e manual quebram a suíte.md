---
title: "pgTAP assume staff_roles vazia: usuários de e2e manual quebram a suíte"
type: trap
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [second-brain, triagem-noturna, trap, outlet_promo]
source_inbox: "699e748f-pgtap-assume-staff-roles-vazia-usuarios-de-e2e-manual-quebra.md"
tier: "L3"
score: 0.71
provenance: sb-nightly-triage
confidence: low
---

# pgTAP assume staff_roles vazia: usuários de e2e manual quebram a suíte

Usuários criados à mão no banco local deixam linhas em staff_roles e quebram contagens e a regra de último admin nos testes. Rodar make db-reset antes do db-test e criar usuários dentro de transação nos testes.

---
title: pgTAP assume staff_roles vazia: usuários de e2e manual quebram a suíte
type: trap
tags: [pgtap, staff_roles, e2e_tests, db_reset, transactions]
created: 2026-11-09
summary: Usuários criados à mão no banco local deixam linhas em staff_roles e quebram contagens e a regra de último admin nos testes. Rodar make db-reset antes do db-test e criar usuários dentro de transação nos testes.
confidence: low

## Contexto
O problema ocorre quando usuários são criados manualmente no banco de dados local, resultando em linhas adicionais em `staff_roles`. Isso afeta negativamente a contagem de usuários e a regra de último admin na suíte de testes.

## Detalhes
- **Problema**: Usuários criados manualmente no banco local deixam linhas em `staff_roles`.
- **Consequências**: Quebra nas contagens de usuários e na regra de último admin nos testes.
- **Recomendações**:
  - Rodar `make db-reset` antes de executar `db-test`.
  - Criar usuários dentro de transações nos testes.

## Próximos passos
1. Implementar o `make db-reset` como parte do pipeline de testes.
2. Atualizar os scripts de teste para criar usuários dentro de transações.
3. Validar a correção dos problemas após as implementações.

## Conexões
- [[Design de Interface com Agente]]
