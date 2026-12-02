---
title: "will-change: transform em section dentro de palco escalado quebra pixel idêntico"
type: concept
created: 2026-11-13
moc: "Design de Interface com Agente"
tags: [css, will-change, transform, engine-v0]
source_inbox: "7ce66f1b-will-change-transform-em-section-dentro-de-palco-escalado-qu.md"
tier: "L3"
score: 0.713
provenance: sb-nightly-triage
confidence: low
---

# will-change: transform em section dentro de palco escalado quebra pixel idêntico

Com o palco escalado por CSS transform (escala 1,5), o will-change da section deixou 1/255 de diferença em borda de chip entre goto e retorno. Use will-change: auto no modo escalado. Uma miniatura clonada também duplica seletores globais como .chip: escope os testes em [data-stage].

# will-change: transform em section dentro de palco escalado quebra pixel idêntico

## Contexto
O problema ocorre quando o palco é escalado usando CSS `transform` (escala 1,5) e a propriedade `will-change` na `section` resulta em uma diferença de 1/255 de pixel na borda do chip entre operações de "goto" e "retornar".

## Detalhes
- **CSS Transform**: O palco é escalado usando `transform: scale(1.5)`.
- **will-change**: A propriedade `will-change` na `section` causa a diferença de pixel.
- **Solução Proposta**: Usar `will-change: auto` no modo escalado.
- **Consideração Adicional**: Uma miniatura clonada duplica seletores globais como `.chip`, portanto, os testes devem ser escopeados em `[data-stage]`.

## Próximos Passos
1. Implementar `will-change: auto` no modo escalado.
2. Escrever testes específicos para a miniatura clonada, escope-os em `[data-stage]`.
3. Validar a correção da diferença de pixel na borda do chip.

## Conexões
- [[Design de Interface com Agente]]
