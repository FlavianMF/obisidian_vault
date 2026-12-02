---
title: "Playwright webServer trava em WSL; suba o servidor à mão"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-mvp4-5]
candidate_id: "57b1834b"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Playwright webServer trava em WSL; suba o servidor à mão

## Contexto
O problema ocorre quando o `make ui-smoke` é executado em um ambiente WSL (Windows Subsystem for Linux), resultando em uma travada do `webServer`. O servidor funciona corretamente quando executado de forma independente.

## Detalhes
- **Problema**: `make ui-smoke` trava após a primeira sondagem HTTP.
- **Contorno**: Subir o `tests.smoke_server` em background e rodar `npx playwright test --reuseExistingServer`.

## Próximos passos
1. Subir o `tests.smoke_server` em background usando `nohup` ou `&`.
2. Executar o teste Playwright com a opção `--reuseExistingServer`.

## Conexões
- [[Design de Interface com Agente]]
