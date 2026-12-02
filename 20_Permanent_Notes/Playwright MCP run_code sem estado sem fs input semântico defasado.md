---
title: "Playwright MCP run_code: sem estado, sem fs, input semântico defasado"
type: concept
created: 2026-11-13
moc: "Design de Interface com Agente"
tags: [playwright, mcp, run_code, stateless, fs, input_semantic, flutter_web]
source_inbox: "9d6a94b4-playwright-mcp-run-code-sem-estado-sem-fs-input-semantico-de.md"
tier: "L3"
score: 0.65
provenance: sb-nightly-triage
confidence: low
---

# Playwright MCP run_code: sem estado, sem fs, input semântico defasado

browser_run_code_unsafe roda em Node sem require/fs e globalThis não persiste entre chamadas, então cada chamada repete os helpers. No Flutter Web, o inputValue do textbox semântico fica defasado após limpar o campo.

## Conexões
- [[Design de Interface com Agente]]
