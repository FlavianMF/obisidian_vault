---
title: "find.byType não casa subclasse em flutter_test"
type: concept
created: 2026-11-13
moc: "Design de Interface com Agente"
tags: [flutter, testing]
source_inbox: "d3ff8781-find-bytype-nao-casa-subclasse-em-flutter-test.md"
tier: "L3"
score: 0.827
provenance: sb-nightly-triage
confidence: low
---

# find.byType não casa subclasse em flutter_test

find.byType(ButtonStyleButton) acha 0 para PrimaryButton. Use find.byWidgetPredicate((w) => w is ButtonStyleButton).

# find.byType não casa subclasse em flutter_test

## Contexto
Quando se tenta encontrar um widget específico usando `find.byType` em testes de Flutter, ele pode não funcionar corretamente para subclasses dos tipos esperados.

## Detalhes
Ao usar `find.byType(ButtonStyleButton)`, o teste pode não encontrar widgets do tipo `PrimaryButton`, pois `find.byType` é case-sensitive e não reconhece subclasse.

## Próximos passos
Para resolver este problema, é recomendado usar `find.byWidgetPredicate((w) => w is ButtonStyleButton)` para encontrar widgets que sejam instâncias de `ButtonStyleButton`, independentemente de serem subclasses ou não.

## Conexões
- [[Design de Interface com Agente]]
