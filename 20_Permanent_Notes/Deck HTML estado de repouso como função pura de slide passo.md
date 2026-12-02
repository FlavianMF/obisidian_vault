---
title: "Deck HTML: estado de repouso como função pura de (slide, passo)"
type: concept
created: 2026-11-20
moc: "Design de Interface com Agente"
tags: [html, deck, state, animation]
source_inbox: "310d9057-deck-html-estado-de-repouso-como-funcao-pura-de-slide-passo.md"
tier: "L3"
score: 0.703
provenance: sb-nightly-triage
confidence: low
---

# Deck HTML: estado de repouso como função pura de (slide, passo)

Toda navegação chama um render puro que reescreve data-state no DOM. Animação WAAPI sem fill fica só como sobreposição, cancelada antes do render.

# Deck HTML: estado de repouso como função pura de (slide, passo)

## Contexto
O padrão descreve uma abordagem para gerenciar o estado de um deck HTML, onde cada slide e passo são representados por funções puras. A navegação entre slides é realizada através de chamadas a essas funções, que reescrevem o estado do DOM.

## Detalhes
- **Navegação**: Todas as operações de navegação (goto, next, prev, hash, tecla) chama uma função pura `render(slide, passo)` que atualiza o estado do DOM.
- **Animação**: A animação é realizada usando a Web Animations API (WAAPI) sem o uso de `fill`. Isso garante que a animação seja cancelada antes da renderização do próximo slide, mantendo a consistência visual.

## Próximos passos
- Implementar a função `render(slide, passo)`.
- Testar a navegação e a animação para garantir que o estado do DOM seja atualizado corretamente.
- Refinar a implementação da animação para evitar sobreposições indesejadas.

## Conexões
- [[Design de Interface com Agente]]
