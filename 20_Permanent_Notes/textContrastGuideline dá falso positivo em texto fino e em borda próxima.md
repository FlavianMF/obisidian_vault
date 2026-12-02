---
title: "textContrastGuideline dá falso positivo em texto fino e em borda próxima"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo]
candidate_id: "9ca05e4e"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# textContrastGuideline dá falso positivo em texto fino e em borda próxima

## Contexto
O guideline `textContrastGuideline` está rejeitando certos elementos do design, como bordas de selo, padrões sob o texto, legendas curtas em `Column stretch`, e `SegmentedButton` selecionado, mesmo que atendam ao token AA de contraste.

## Detalhes
- **Projeto**: outlet_promo
- **Fonte**: agent

O problema ocorre porque o guideline está inflando a caixa do `Text` em 4 dp, o que resulta em pixels adicionais que não são visíveis no design original. Isso leva ao rejeição de elementos que, na realidade, atendem aos requisitos de acessibilidade.

## Próximos passos
- Corrigir o widget: aumentar o padding, recortar o padrão, e usar `ExcludeSemantics` em legenda de dev.
- Evitar baixar o limite de contraste definido pelo guideline.

## Conexões
- [[Design de Interface com Agente]]
