---
title: "Flutter Web só põe inputmode no iOS e no Android"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, feat-prd2-2-auth]
candidate_id: "a630f154"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Flutter Web só põe inputmode no iOS e no Android

## Contexto
O engine do Flutter aplica o atributo `inputmode` apenas em dispositivos iOS e Android. No navegador Chromium de desktop, esse atributo nunca é aplicado.

## Detalhes
- **TextField de uma linha**: Perdeu o atributo `autocomplete=one-time-code`.
- **Textarea com maxLines null**: Fica sem o atributo `inputmode`.

## Próximos passos
- Verificar se há uma solução alternativa para o problema no Flutter Web.
- Documentar o comportamento atual para evitar confusão futura.

## Conexões
- [[Design de Interface com Agente]]
