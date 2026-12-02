---
title: "Impeccable detect não conhece escopo de tema CSS"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo]
candidate_id: "59efdac6"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Impeccable detect não conhece escopo de tema CSS

## Contexto
O detector da impeccable lê variáveis CSS sem considerar o escopo de tema, acusando erroneamente low-contrast em tokens que, na verdade, têm contraste adequado.

## Detalhes
Em páginas com dois temas (por exemplo, tema claro e tema escuro), o detector pode acusar erroneamente low-contrast em elementos que, ao serem calculados manualmente, têm contraste suficiente. Isso ocorre porque o detector não reconhece o escopo de tema corretamente.

## Próximos passos
1. **Verificar manualmente**: Confirme o contraste dos elementos em questão usando ferramentas de cálculo de contraste.
2. **Ignorar o achado**: Se o contraste for suficiente, ignore o aviso do detector.
3. **Registrar o motivo**: Documente o motivo pelo qual o achado foi ignorado, para futuras referências.

---

## Conexões
- [[Design de Interface com Agente]]
