---
title: "js_interop callMethod corta argumentos no 1º null"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo-ev]
candidate_id: "d3a0f94e"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# js_interop callMethod corta argumentos no 1º null

## Contexto
Em Flutter Web, ao usar `JSObject.callMethod`, os argumentos são passados corretamente, exceto quando o primeiro argumento é `null`. Isso resulta em chamadas sem argumentos, levando a `TypeError`.

## Detalhes
- **Problema**: Quando `history.replaceState` é chamado com `state` como `null` na 1ª carga, a chamada resulta em uma chamada sem argumentos, lançando `TypeError`.
- **Solução**: Utilize `callMethodVarArgs` para passar a lista completa de argumentos.
- **Impacto**: A URL de retorno do Auth fica suja.

## Armadilhas
- **Testes VM insuficientes**: Atualmente, nenhum teste de VM captura o problema. O problema só é visível no navegador.

## Próximos passos
- Implementar a solução usando `callMethodVarArgs`.
- Adicionar testes de unidade para garantir que a chamada seja feita corretamente.
- Realizar testes em diferentes navegadores para validar a correção.

## Conexões
- [[Design de Interface com Agente]]
