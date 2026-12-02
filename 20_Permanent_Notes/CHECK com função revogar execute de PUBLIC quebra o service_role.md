---
title: "CHECK com função: revogar execute de PUBLIC quebra o service_role"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo]
candidate_id: "b1938640"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# CHECK com função: revogar execute de PUBLIC quebra o service_role

## Contexto
No projeto `outlet_promo`, foi identificado um problema relacionado à segurança das constraints no banco de dados. Especificamente, a CHECK constraint está sendo executada com o papel do usuário que grava os dados, e não com o papel `public` ou `anon`.

## Detalhes
A CHECK constraint em questão precisa de permissão para executar uma função específica. No entanto, apenas o revogamento da permissão `execute` para o papel `public` é suficiente, o que resulta em um comportamento inesperado. A função usada na constraint requer a permissão `execute` para o papel `service_role`, que não foi revogada.

## Próximos passos
- Reavaliar as permissões necessárias para a CHECK constraint.
- Verificar se a função usada na constraint pode ser alterada para não exigir a permissão `execute` para o papel `service_role`.
- Testar a alteração para garantir que não cause outros problemas de segurança.

## Conexões
- [[Design de Interface com Agente]]
