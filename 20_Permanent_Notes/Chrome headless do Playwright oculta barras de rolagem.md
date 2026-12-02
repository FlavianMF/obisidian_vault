---
title: "Chrome headless do Playwright oculta barras de rolagem"
type: concept
created: 2026-11-13
moc: "Design de Interface com Agente"
tags: [playwright, chrome, headless, scrollbars]
source_inbox: "1a2a9f7a-chrome-headless-do-playwright-oculta-barras-de-rolagem.md"
tier: "L2"
score: 0.96
provenance: sb-nightly-triage
confidence: low
---

# Chrome headless do Playwright oculta barras de rolagem

No headless, clientWidth é igual a innerWidth mesmo com estouro, porque as barras ficam ocultas. Meça a rolagem por scrollWidth/scrollHeight contra clientWidth/clientHeight e por scrollX/scrollY.

# Chrome headless do Playwright oculta barras de rolagem

## Contexto
No modo headless do Playwright, o comportamento das barras de rolagem é diferente em comparação com o modo normal. Quando as barras de rolagem são ocultas, `clientWidth` e `innerWidth` retornam o mesmo valor, o que pode levar a erros na medida de elementos.

## Detalhes
Quando as barras de rolagem estão visíveis, `clientWidth` retorna a largura interna do elemento, excluindo as barras de rolagem. No entanto, em modo headless, as barras de rolagem são ocultas, e `clientWidth` é igual a `innerWidth`. Para corrigir isso, é necessário medir a rolagem usando `scrollWidth` e `scrollHeight`, em vez de `clientWidth` e `innerWidth`.

## Próximos passos
- Implementar uma função para ajustar as medidas dos elementos em modo headless do Playwright.
- Testar a função em diferentes cenários para garantir que ela funcione corretamente.

## Conexões
- [[Design de Interface com Agente]]
