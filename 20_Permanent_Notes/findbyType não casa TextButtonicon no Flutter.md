---
title: "find.byType não casa TextButton.icon no Flutter"
type: concept
created: 2026-11-13
moc: "Design de Interface com Agente"
tags: [flutter, testing, widget-testing]
source_inbox: "599cfa15-find-bytype-nao-casa-textbutton-icon-no-flutter.md"
tier: "L3"
score: 0.893
provenance: sb-nightly-triage
confidence: low
---

# find.byType não casa TextButton.icon no Flutter

TextButton.icon cria subclasse privada; find.byType(TextButton) e widgetWithText falham. Busque por find.text ou byWidgetPredicate.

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
