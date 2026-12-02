---
title: "launchUrl no Flutter Web volta antes de a pagina sair"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, feat-prd2-2-auth]
candidate_id: "f47a8a78"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# launchUrl no Flutter Web volta antes de a pagina sair

## Contexto
No Flutter Web, a função `launchUrl(uri, webOnlyWindowName: '_self')` é usada para abrir uma URL em uma nova janela ou substituir a janela atual. No entanto, há um comportamento inesperado onde a função retorna antes da navegação ser concluída.

## Detalhes
- **Problema**: Quando o botão que chama `launchUrl` é clicado duas vezes rapidamente (dblclick), o estado do botão é zerado quando o Future retornado pela função completa, permitindo que o botão seja clicado novamente.
- **Impacto**: Isso pode levar a comportamentos inesperados, como a abertura de dois authorize OAuth com `code_challenge` diferentes.
- **Reproducção**: O problema ocorre quando o fluxo sai da página e o botão é clicado novamente.

## Armadilhas
- **Clique duplo**: O botão pode ser clicado duas vezes rapidamente, causando o problema descrito.
- **Estado do botão**: O estado do botão é zerado quando o Future retorna, permitindo que o botão seja clicado novamente.

## Próximos passos
1. **Provar o comportamento**: Criar um fake que simule a conclusão da função `launchUrl` na hora, para provar o problema.
2. **Investigar a causa**: Descobrir por que a função retorna antes da navegação ser concluída.
3. **Implementar uma solução**: Propor uma solução para evitar o comportamento inesperado, como desabilitar o botão durante o intervalo de 2 segundos após o clique.

## Conexões
- [[Design de Interface com Agente]]
