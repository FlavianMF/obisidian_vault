---
title: "route do Playwright não pega o alvo de redirect 302 da navegação de topo"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo-ev]
candidate_id: "a1b6653b"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# route do Playwright não pega o alvo de redirect 302 da navegação de topo

## Contexto
O problema ocorre ao tentar interceptar uma navegação de topo no Playwright, onde a URL inicial redireciona para outra URL (302). O `route.fulfill` não está conseguindo capturar o destino do redirect.

## Detalhes
- **URL Inicial**: https://accounts.google.com/**
- **Endpoint**: /authorize
- **Problema**: O navegador finaliza a navegação na página real do Google, em vez de seguir o redirect.
- **Projeto**: outlet_promo-ev

## Próximos passos
1. Interceptar a URL que responde o 302.
2. Realizar um `fetch` manual sem seguir o redirect.
3. Validar se o destino capturado é o esperado.

## Conexões
- [[Design de Interface com Agente]]
