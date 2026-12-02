---
title: "Flutter Web release minifica runtimeType.toString()"
type: concept
created: 2026-11-13
moc: "Tecnologias Web"
tags: [flutter, web, minificação, runtimeType]
source_inbox: "2282ad4a-flutter-web-release-minifica-runtimetype-tostring.md"
tier: "L3"
score: 0.943
provenance: sb-nightly-triage
confidence: low
---

# Flutter Web release minifica runtimeType.toString()

Checar exceção de rede por nome de tipo (runtimeType.toString() == 'ClientException') passa no teste de unidade e falha no build web de release, que minifica o nome. O offline mostrou o texto genérico no Playwright. Use is-check de tipo ou classificação explícita, e prove no build de release.

# Flutter Web release minifica runtimeType.toString()

## Contexto
O problema ocorre em um projeto Flutter Web onde a verificação de exceções de rede é feita usando `runtimeType.toString() == 'ClientException'`. Este código passa nos testes de unidade, mas falha no build de release do Flutter Web, que minifica o nome do tipo.

## Detalhes
- **Projeto**: outlet_promo-ev-prd2-3
- **Fonte**: agent
- **Contagem**: 1
- **Sessões**: 1
- **IDs de Sessão**: e370d297-a58c-4ab5-bdc2-8f963bf494b0

## Armadilhas
- Minificação do nome do tipo em builds de release do Flutter Web.
- Falha na verificação de exceções de rede devido à minificação.

## Próximos passos
- Implementar uma verificação de tipo mais robusta, como `is-check` ou classificação explícita.
- Provar o funcionamento da nova verificação no build de release do Flutter Web.

## Conexões
- [[Tecnologias Web]]
