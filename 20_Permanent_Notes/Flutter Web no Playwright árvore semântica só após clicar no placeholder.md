---
title: "Flutter Web no Playwright: árvore semântica só após clicar no placeholder"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [flutter, playwright, accessibility, click, viewport]
source_inbox: "a47008ac-flutter-web-no-playwright-arvore-semantica-so-apos-clicar-no.md"
tier: "L3"
score: 0.787
provenance: sb-nightly-triage
confidence: low
---

# Flutter Web no Playwright: árvore semântica só após clicar no placeholder

O snapshot só mostra 'Enable accessibility' e o click falha (fora do viewport). Disparar via evaluate: document.querySelector('flt-semantics-placeholder').click(). Para teste manual servir build/web com fallback SPA. Magic link PKCE só vale no mesmo navegador que pediu.

# Flutter Web no Playwright: árvore semântica só após clicar no placeholder

## Contexto
O problema ocorre ao realizar testes automatizados em uma aplicação Flutter Web usando o Playwright. O snapshot gerado pelo Playwright não inclui a árvore semântica completa, e um clique no elemento `flt-semantics-placeholder` falha porque o elemento está fora da viewport.

## Detalhes
- **Projeto**: outlet_promo
- **Fonte**: agent

### Solução provisória
Para contornar o problema temporariamente, pode-se disparar o clique via JavaScript usando o método `evaluate` do Playwright:
```javascript
page.evaluate(() => {
  document.querySelector('flt-semantics-placeholder').click();
});
```

### Considerações adicionais
- Para testes manuais, é recomendável servir a aplicação Flutter Web com um fallback SPA (Single Page Application) para garantir que todos os elementos estejam visíveis.
- O magic link PKCE só é válido no mesmo navegador que solicitou o link.

## Próximos passos
1. Investigar por que a árvore semântica não está sendo carregada corretamente inicialmente.
2. Implementar uma solução mais robusta para garantir que os elementos estejam visíveis antes de realizar cliques.
3. Verificar se há alguma configuração específica do Playwright ou Flutter Web que possa resolver o problema.

## Conexões
- [[Design de Interface com Agente]]
