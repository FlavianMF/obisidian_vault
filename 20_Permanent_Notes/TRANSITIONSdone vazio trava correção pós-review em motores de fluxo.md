---
title: "TRANSITIONS['done'] vazio trava correção pós-review em motores de fluxo"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, flows-editor]
candidate_id: "1fa6e02f"
tier: "L3"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# TRANSITIONS['done'] vazio trava correção pós-review em motores de fluxo

## Contexto
No flows-editor (engine/run_state.py), o nó `done` está configurado como um `frozenset()` sem saída. Durante a revisão, foi solicitada a correção desse nó que já estava considerado "feito". No entanto, o motor de fluxo não permitiu reabrir o nó para a correção, e foi necessário disparar um agente avulso fora do fluxo para resolver o problema.

## Detalhes
- **Projeto**: flows-editor
- **Fonte**: agent
- **Ocorrências**: 1
- **Sessões**: 1
- **IDs de Sessão**: afd0fd64-90c2-48bc-8d0f-afb6c43329a8

## Próximos passos
- Verificar se existe um caminho de volta para a fase terminal antes de assumir que é possível corrigir o nó `done` depois da revisão.
- Implementar uma verificação adicional no motor de fluxo para evitar problemas semelhantes no futuro.

## Conexões
- [[Design de Interface com Agente]]
