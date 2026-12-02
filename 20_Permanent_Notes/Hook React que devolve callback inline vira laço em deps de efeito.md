---
title: "Hook React que devolve callback inline vira laço em deps de efeito"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-mvp4-5]
candidate_id: "d011fea4"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Hook React que devolve callback inline vira laço em deps de efeito

## Contexto
Um hook de polling devolvia `refresh: () => kickRef.current()` como função nova a cada render. Um efeito com `refresh` nas dependências chamava `refresh` depois de todo render, e cada resposta gerava render novo: 387 pedidos em 500 ms.

## Detalhes
O problema ocorreu porque o hook estava retornando uma nova função a cada render, causando um laço infinito de re-rendering. Para corrigir isso, devolva callbacks do hook com `useCallback` e dependências vazias, apoiadas em `ref` estável.

## Próximos passos
- Implementar a correção usando `useCallback` e `useRef`.
- Testar a função com `renderHook`, `rerender` e `toBe` para garantir que a identidade da função não mude entre renders.

## Conexões
- [[Design de Interface com Agente]]
