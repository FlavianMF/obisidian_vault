---
title: "launchUrl _self no Flutter Web devolve antes de a página sair"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo-ev]
candidate_id: "6d09da33"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# launchUrl _self no Flutter Web devolve antes de a página sair

## Contexto
No Flutter Web, a função `launchUrl` é usada para abrir uma URL em uma nova janela ou guia. No entanto, há um comportamento inesperado onde a função retorna `true` imediatamente, antes que a página realmente saia.

## Detalhes
- **Problema**: Quando se usa `launchUrl(webOnlyWindowName: '_self')`, a função retorna `true` imediatamente, independentemente de a página ter realmente saído.
- **Consequências**:
  - Zerar o estado de ocupado após o `await` libera o botão, permitindo que o usuário clique novamente.
  - O toque duplo resulta em duas chamadas `authorize OAuth` com `code_challenge` diferentes, possivelmente causando problemas de autenticação.
- **Testes Realizados**:
  - Teste de widget com `Future` pendente não pega o resultado da chamada `launchUrl`.

## Próximos Passos
1. Investigar a causa raiz do comportamento inesperado de `launchUrl`.
2. Implementar uma solução para garantir que a função retorne apenas após a conclusão real da navegação.
3. Testar novamente o widget para garantir que o problema foi resolvido.
4. Documentar o comportamento e a solução encontrada para evitar problemas futuros.

## Conexões
- [[Design de Interface com Agente]]
