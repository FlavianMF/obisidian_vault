---
title: "usePolling: poll.data fica velho no primeiro render após trocar key"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-mvp4-5]
candidate_id: "c6d08e4b"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# usePolling: poll.data fica velho no primeiro render após trocar key

## Contexto
No projeto `traycer-mvp4-5`, foi identificado um problema relacionado ao uso do hook `usePolling`. Especificamente, quando a chave (`key`) é alterada, o estado `poll.data` mantém o valor do run anterior durante o primeiro render.

## Detalhes
O problema ocorre porque o efeito que limpa o estado `poll.data` só é executado após o primeiro render. Durante esse período, o componente ainda exibe os dados do run anterior. Além disso, há uma armadilha onde o `localStorage` grava o novo `id` antes de carregar os dados.

Para resolver este problema, é sugerido guardar o objeto velho em uma referência (`ref`) e compará-lo com o novo estado. Dessa forma, é possível garantir que o componente exiba os dados corretos após a troca da chave.

## Próximos passos
1. Implementar a armazenamento do objeto velho em uma `ref`.
2. Comparar o objeto velho com o novo estado no primeiro render.
3. Atualizar o estado `poll.data` apenas se necessário.
4. Realizar testes para garantir que o problema foi resolvido.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
