---
title: "flows-editor: motor não reabre nó done"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, flows-editor]
candidate_id: "d3ce7c47"
tier: "L3"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# flows-editor: motor não reabre nó done

# Contexto
O problema ocorre no flows-editor, onde um nó que foi concluído (done) não retorna ao estado de execução (running). A função `request_adjustment` parece ser a única que pode ser usada para alterar o estado do nó, mas ela só é válida quando o nó está em estado `awaiting_gate`.

# Detalhes
- **Projeto**: flows-editor
- **Fonte**: agent
- **Contagem**: 1
- **Sessões**: 1
- **IDs de Sessão**: a2ffd0f7-17cf-4ea4-955d-cf7b8a65a249

# Próximos passos
Para corrigir este problema, é sugerido disparar um agente avulso para reabrir o nó done.

## Conexões
- [[Design de Interface com Agente]]
