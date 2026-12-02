---
title: "SPA fallback no Hosting devolve 200 para páginas que não existem"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-cosmic-wombat-0e033100fc43]
candidate_id: "c6603f8b"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# SPA fallback no Hosting devolve 200 para páginas que não existem

## Contexto
O problema ocorre no projeto `traycer-cosmic-wombat-0e033100fc43`, onde o fallback do Single Page Application (SPA) no hosting devolve um status HTTP 200 para páginas que não existem.

## Detalhes
- **URLs afetadas**: `/termos`, `/privacidade`, `/descadastro`
- **Projeto**: `traycer-cosmic-wombat-0e033100fc43`
- **Fonte**: agent
- **Ocorrências**: 1
- **Sessões**: 1

Para provar que uma fase foi ao ar, é necessário:
1. Grepar marcadores no `main.dart.js` (como `accept_terms` e `complete_onboarding`).
2. Ler os steps do gh run view.

## Próximos passos
- Verificar a configuração de rewrites no hosting.
- Confirmar se as páginas estáticas para `/termos`, `/privacidade` e `/descadastro` estão corretamente configuradas.
- Testar manualmente as URLs afetadas para garantir que o problema persista.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
