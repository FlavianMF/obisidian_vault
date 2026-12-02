---
title: "auth.audit_log_entries guarda o e-mail sem FK para auth.users"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-cosmic-wombat-0e033100fc43]
candidate_id: "9e4f4129"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# auth.audit_log_entries guarda o e-mail sem FK para auth.users

## Contexto
O sistema `auth` possui uma tabela `audit_log_entries` que registra entradas de auditoria. Essa tabela guarda o e-mail dos usuários diretamente no payload, sem estabelecer uma chave estrangeira para a tabela `users`.

## Detalhes
- **Problema**: Quando um usuário é excluído da tabela `auth.users`, as entradas correspondentes em `auth.audit_log_entries` não são removidas.
- **Consequência**: Isso pode levar a dados sensíveis (e-mails) persistindo no sistema, potencialmente violando leis de proteção de dados como LGPD.
- **Implicações**: A exclusão de usuários por razões legais (como menores de idade) requer a remoção dessas entradas de auditoria.

## Armadilhas
- **Dificuldade na remoção**: As entradas em `auth.audit_log_entries` não são associadas a nenhuma chave estrangeira, tornando difícil identificar e remover todas as instâncias de um usuário específico.
- **Procura extensa**: A exclusão de usuários pode exigir uma busca extensa por e-mails em todo o schema `auth`, aumentando o tempo e complexidade da operação.

## Próximos passos
- Confirmar a hipótese do kit prd2-3-onboarding.
- Realizar uma pesquisa para identificar todas as tabelas que podem conter e-mails dos usuários.
- Desenvolver um script ou procedimento para remover essas entradas de auditoria quando um usuário é excluído.
- Testar o procedimento em um ambiente de desenvolvimento antes de implementá-lo em produção.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
