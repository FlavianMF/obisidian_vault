---
title: "Liberar nó awaiting_quota exige bypass único no _spawn"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, flows-editor]
candidate_id: "5e3ff75c"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Liberar nó awaiting_quota exige bypass único no _spawn

## Contexto
No flows-editor, ao tentar mover um nó do estado `awaiting_quota` para `running` sem um filho, ocorre um comportamento inesperado. O método `_poll` chama `_spawn`, que lê a cota novamente e devolve o nó ao estado `awaiting_quota`.

## Detalhes
- **Problema**: Mover `awaiting_quota` para `running` sem filho não basta.
- **Causa**: O método `_spawn` lê a cota de novo e devolve o nó ao estado `awaiting_quota`.
- **Solução**: A função `release_quota` grava `ns.quota_override`, mas o `_spawn` ignora o limite uma vez (used=true).

## Próximos passos
- Investigar como o `_spawn` lida com a cota quando `ns.quota_override` está em uso.
- Explorar possíveis modificações no código para permitir o bypass do limite de quota.

## Conexões
- [[Design de Interface com Agente]]
