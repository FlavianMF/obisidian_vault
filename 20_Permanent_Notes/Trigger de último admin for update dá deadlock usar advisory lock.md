---
title: "Trigger de último admin: for update dá deadlock, usar advisory lock"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [postgresql, trigger, deadlock, advisory_lock]
source_inbox: "1dc766e9-trigger-de-ultimo-admin-for-update-da-deadlock-usar-advisory.md"
tier: "L3"
score: 0.907
provenance: sb-nightly-triage
confidence: low
---

# Trigger de último admin: for update dá deadlock, usar advisory lock

Em BEFORE DELETE/UPDATE, a linha-alvo já foi travada antes do trigger, então order by + for update não evita deadlock entre dois admins se removendo (40P01). Usar pg_advisory_xact_lock(hashtext(chave)) no início do trigger, contar só admin utilizável (confirmado, não banido) e cobrir TRUNCATE e cascade de auth.users.

# Trigger de último admin: for update dá deadlock, usar advisory lock

## Contexto
No projeto `outlet_promo`, há um trigger em uma tabela que causa deadlock quando dois admins tentam remover linhas simultaneamente. O erro `40P01` indica que o deadlock ocorreu.

## Detalhes
O problema ocorre porque, em BEFORE DELETE/UPDATE, a linha-alvo já foi travada antes do trigger. Mesmo com o uso de `order by` e `for update`, não é possível evitar o deadlock entre dois admins removendo linhas ao mesmo tempo.

Para resolver este problema, foi sugerido usar `pg_advisory_xact_lock(hashtext(chave))` no início do trigger. Isso garante que apenas um admin possa entrar na seção crítica ao mesmo tempo, evitando deadlocks.

Além disso, é necessário contar só os admins utilizáveis (confirmados, não banidos) e cobrir o caso de `TRUNCATE` e cascade de `auth.users`.

## Próximos passos
- Implementar `pg_advisory_xact_lock(hashtext(chave))` no trigger.
- Adicionar lógica para contar apenas admins utilizáveis.
- Testar a implementação em ambientes de desenvolvimento e produção.
- Documentar o processo e as mudanças feitas.

## Conexões
- [[Design de Interface com Agente]]
