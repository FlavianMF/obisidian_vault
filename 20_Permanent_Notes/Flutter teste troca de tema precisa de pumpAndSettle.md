---
title: "Flutter teste: troca de tema precisa de pumpAndSettle"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo]
candidate_id: "44f65684"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Flutter teste: troca de tema precisa de pumpAndSettle

## Contexto
Durante os testes de Flutter, foi identificado um comportamento inesperado ao alterar o tema do aplicativo. O `AnimatedTheme` só atualiza no próximo frame, o que pode levar a problemas em testes assíncronos.

## Detalhes
Ao trocar o `ThemeMode`, o teste espera apenas 1 segundo com `pump(1s)`, mas o tema antigo ainda é exibido. Para garantir que o tema novo seja aplicado corretamente, deve-se usar `pumpAndSettle` após a troca do `ThemeMode`.

## Próximos passos
- Verificar se todos os testes relacionados à troca de tema estão atualizados para usar `pumpAndSettle`.
- Documentar este comportamento em um guia de testes Flutter.
- Considerar a possibilidade de criar uma função utilitária para facilitar a troca de temas em testes.

## Conexões
- [[Design de Interface com Agente]]
