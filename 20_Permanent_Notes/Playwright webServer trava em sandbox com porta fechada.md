---
title: "Playwright webServer trava em sandbox com porta fechada"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-stellar-beaver-475de3cf1b9e]
candidate_id: "727b77b6"
tier: "L3"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Playwright webServer trava em sandbox com porta fechada

## Contexto
No ambiente de sandbox, ao tentar conectar a uma porta fechada, o `webServer` do Playwright trava em vez de recusar a conexão. Isso ocorre porque o servidor do Playwright sonda a porta antes de iniciar o servidor.

## Detalhes
- **Problema**: O `webServer` trava ao tentar conectar à uma porta fechada.
- **Solução**: Subir o servidor manualmente e configurar `reuseExistingServer: true`.
- **Observação**: O cache do Chromium pode estar em uma revisão antiga, o que pode causar problemas. Para resolver isso, execute `npx playwright install chromium`.

## Próximos passos
1. Subir o servidor manualmente.
2. Configurar `reuseExistingServer: true` no código do Playwright.
3. Verificar e atualizar o cache do Chromium se necessário.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
