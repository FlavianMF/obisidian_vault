---
title: "React: refresh() após mutação gera from velho e 409 falso; use setData otimista"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-stellar-beaver-475de3cf1b9e]
candidate_id: "745e979b"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# React: refresh() após mutação gera from velho e 409 falso; use setData otimista

## Contexto
Ao usar `usePolling` em um componente React, após uma mutação no backend (como um POST), o estado do componente controlado pelo select retorna ao valor anterior até que a próxima chamada de polling atualize o estado. Isso pode levar a um comportamento inesperado, como um 409 Conflict falso.

## Detalhes
1. **Problema**: Após uma mutação no backend, o estado do componente controlado pelo select retorna ao valor anterior.
2. **Solução**: Utilize `poll.setData` para atualizar o estado com base no board atual e chame `refresh()` após a atualização.
3. **Considerações**: No jsdom, o `relatedTarget` de `dragleave` precisa ser definido usando `Object.defineProperty`, pois não é suportado diretamente.

## Próximos passos
- Implementar a lógica para usar `poll.setData` após a mutação.
- Testar a implementação em diferentes ambientes, incluindo jsdom.
- Verificar se o comportamento de `dragleave` está sendo corretamente tratado.

## Conexões
- [[Design de Interface com Agente]]
