---
title: "auth.audit_log_entries e flow_state guardam e-mail sem FK para auth.users"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, feat-prd2-3-onboarding]
candidate_id: "3b6c6176"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# auth.audit_log_entries e flow_state guardam e-mail sem FK para auth.users

## Contexto
O problema ocorre quando se tenta purgar usuários do sistema, utilizando a operação `DELETE` em `auth.users`. Devido à configuração de cascata (`ON DELETE CASCADE`), as tabelas `identities`, `sessions` e `one_time_tokens` são corretamente apagadas. No entanto, as tabelas `audit_log_entries` e `flow_state` não são afetadas, pois elas não têm uma chave estrangeira (`FK`) referenciando `auth.users`.

## Detalhes
- **Tabelas afetadas**: `audit_log_entries`, `flow_state`
- **Problema**: Quando um usuário é excluído, os registros de auditoria e o estado de fluxo associados não são removidos.
- **Consequências**: Isso pode levar a dados sensíveis (como e-mails) persistindo no sistema, mesmo após a exclusão do usuário.

## Armadilhas
- **Cascata insuficiente**: A cascata (`ON DELETE CASCADE`) só apaga as tabelas direta e indiretamente relacionadas a `auth.users`, mas não as tabelas `audit_log_entries` e `flow_state`.
- **Dados sensíveis persistindo**: Sem uma chave estrangeira, os dados sensíveis (como e-mails) em `audit_log_entries` podem permanecer no sistema.

## Próximos passos
1. **Varredura do schema auth**: Realizar uma varredura no schema `auth` para identificar todas as tabelas que possuem colunas contendo e-mails.
2. **Atualização das tabelas**: Adicionar uma chave estrangeira (`FK`) em `audit_log_entries` e `flow_state` referenciando `auth.users`.
3. **Purge de LGPD**: Implementar um processo para apagar essas tabelas na mesma transação que a exclusão do usuário, garantindo a conformidade com a LGPD.
4. **Testes**: Realizar testes rigorosos para garantir que o purge seja realizado corretamente e que não haja dados sensíveis persistindo no sistema.

## Conexões
- [[Design de Interface com Agente]]
