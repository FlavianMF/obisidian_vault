---
title: "agy tem hooks.json com SessionStart, PostToolUse e Stop"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, traycer-clever-badger-8f039df7bb39]
candidate_id: "115bff01"
tier: "L3"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# agy tem hooks.json com SessionStart, PostToolUse e Stop

## Contexto
O agy lê hooks.json (JSON em formato camelCase) via stdin/stdout. Este arquivo contém hooks que permitem personalizar o comportamento do agy em diferentes momentos da execução.

## Detalhes
- **SessionStart**: Injeta contexto via injectSteps.
- **PostToolUse**: Executa ações após o uso de uma ferramenta.
- **Stop**: Com decision=continue, re-entra no loop principal.

Permite portar os hooks do second brain do Claude para o agy.

## Próximos passos
- Confirmar o caminho global do hooks.json (provável ~/.gemini/config).
- Implementar a leitura e processamento dos hooks no agy.
- Testar a integração com o second brain do Claude.

## Conexões
- [[Design de Interface com Agente]]
