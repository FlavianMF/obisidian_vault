---
title: "TextField custa ~350 KB no main.dart.js do Flutter Web"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, feat-prd2-2-auth]
candidate_id: "0f26a1d5"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# TextField custa ~350 KB no main.dart.js do Flutter Web

# Contexto
No consumer Flutter Web (3.47), o primeiro TextField do app somou 358 KB ao main.dart.js. go_router, telas e adaptadores somaram 157 KB.

# Detalhes
Meça o custo com uma constante de compilação que tira o widget, antes de fixar um teto de bundle. Considere import deferred para telas de entrada.

# Próximos passos
- Medir o impacto do TextField em main.dart.js.
- Implementar import deferred para telas de entrada.
- Fixar um teto de bundle para otimizar o tamanho do bundle.

## Conexões
- [[Design de Interface com Agente]]
