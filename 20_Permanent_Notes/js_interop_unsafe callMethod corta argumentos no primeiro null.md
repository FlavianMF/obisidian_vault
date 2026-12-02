---
title: "js_interop_unsafe callMethod corta argumentos no primeiro null"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, feat-prd2-2-auth]
candidate_id: "8cc06527"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# js_interop_unsafe callMethod corta argumentos no primeiro null

## Contexto
Em Dart web, ao usar `JSObject.callMethod(name, a, b, c)`, se o primeiro argumento for `null`, ele pode ser cortado ou ignorado. Isso ocorre porque o método `callMethod` não é capaz de lidar corretamente com argumentos `null`.

## Detalhes
Quando se tenta usar `history.replaceState(history.state, '', url)` com `state` como `null` na primeira carga da aplicação, o método `replaceState()` é chamado sem o argumento `state`, resultando em um `TypeError`. Para evitar esse problema, é necessário envolver o código em um bloco `try/catch` para capturar e lidar com o `TypeError`.

Outra solução é usar `callMethodVarArgs` ou configurar um binding external tipado para garantir que os argumentos sejam passados corretamente.

## Próximos passos
- Implementar a solução usando `callMethodVarArgs`.
- Configurar um binding external tipado para garantir que os argumentos sejam passados corretamente.
- Testar a aplicação após as alterações para garantir que o problema não persista.

## Conexões
- [[Design de Interface com Agente]]
