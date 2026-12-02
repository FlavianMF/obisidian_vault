---
title: "usePolling: enabled=false apaga o erro e religa o polling"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-mvp4-5]
candidate_id: "4bdb40cb"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# usePolling: enabled=false apaga o erro e religa o polling

## Contexto
No hook `usePolling`, a mudança do valor de `enabled` ou `key` zera os valores de `data` e `error` no efeito. Isso pode levar a um laço de religação se `enabled` for derivado de `poll.error` (ex.: `notFound`). 

## Detalhes
Para evitar este comportamento, é necessário guardar o erro específico (ex.: `404`) em um estado próprio (`missing = id`) e usar esse estado para controlar `enabled`. Dessa forma, quando `poll.error` for `notFound`, `missing` será verdadeiro e `enabled` será falso, evitando a religação.

## Próximos passos
1. Implementar o estado `missing` em `usePolling`.
2. Derivar `enabled` de `missing` para controlar o polling.
3. Testar a implementação para garantir que o laço de religação seja evitado.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
