---
title: "Reset de subgrafo em loop: clear()+update() no lugar"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, flows-editor]
candidate_id: "94902ff4"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Reset de subgrafo em loop: clear()+update() no lugar

## Contexto
No motor de `flows-editor`, ao lidar com o estado compartilhado em um dicionário, é necessário reabrir nós que foram marcados como concluídos (done) para pendentes (pending). No entanto, a transição direta de done para pending é proibida por TRANSITIONS.

## Detalhes
Para resolver este problema, o padrão sugere usar `target.clear()` seguido por `target.update(new_state)`. Este método garante que as referências guardadas por `_step` não sejam perdidas. É importante notar que o contador do nó gatilho deve ser gravado DEPOIS do reset para evitar problemas com runs antigos.

## Próximos passos
- Implementar a lógica de `clear()` e `update()` no motor.
- Adicionar testes unitários para garantir que o comportamento seja conforme esperado.
- Documentar a nova abordagem no manual do usuário.

## Conexões
- [[Design de Interface com Agente]]
