---
title: "Perfil persistente do Playwright MCP guarda service worker de outro build"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo-ev]
candidate_id: "690ba201"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Perfil persistente do Playwright MCP guarda service worker de outro build

No PWA Flutter com sw.js proprio, o contexto padrão do Playwright MCP guarda o worker de um build anterior. O worker novo fica em espera, e o app mostra o banner de versão nova a cada carga.

## Conexões
- [[Design de Interface com Agente]]
