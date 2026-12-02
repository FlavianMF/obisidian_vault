---
title: "find.byType nao casa TextButton.icon no Flutter"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, feat-prd2-3-onboarding]
candidate_id: "599cfa15"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# find.byType nao casa TextButton.icon no Flutter

# find.byType não casa TextButton.icon no Flutter

## Contexto
Ao usar `find.byType(TextButton)` para encontrar um `TextButton.icon` em testes de widget Flutter, pode ocorrer falha porque `TextButton.icon` cria uma subclasse privada.

## Detalhes
- **Problema**: `find.byType(TextButton)` e `widgetWithText` não conseguem localizar o `TextButton.icon`.
- **Causa**: `TextButton.icon` é uma subclasse privada de `TextButton`, o que causa problemas na detecção.
- **Solução**: Use `find.text` para encontrar o texto do botão ou `byWidgetPredicate` para criar um predicado personalizado.

## Próximos passos
- Verificar se o uso de `find.text` resolve o problema.
- Implementar `byWidgetPredicate` se necessário.

## Conexões
- [[Design de Interface com Agente]]
