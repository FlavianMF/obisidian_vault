---
title: "pageReporting=false no .wslconfig impede o WSL2 de devolver RAM ao Windows"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-dotfiles-clever-falcon-ce15281455b8]
candidate_id: "4eb85721"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# pageReporting=false no .wslconfig impede o WSL2 de devolver RAM ao Windows

A chave desliga o relato de páginas livres, então a VM retem o teto de memory= de forma permanente. Em notebook com host disputando RAM (inferência nativa, navegador), isso estrangula o Windows. Use [experimental] autoMemoryReclaim=gradual em vez dela.

## Conexões
- [[Design de Interface com Agente]]
