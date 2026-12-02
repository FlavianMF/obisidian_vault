---
title: "No final em done fecha o run e esvazia campos ligados a status active"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-stellar-beaver-475de3cf1b9e]
candidate_id: "7900ae2e"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# No final em done fecha o run e esvazia campos ligados a status active

## Contexto
No contexto de um motor de fluxo, quando o último nó do fluxo vira terminal, o estado do run inteiro é atualizado para "done". Isso pode levar a problemas quando campos que dependem do status active do run ficam vazios, afetando a UI e a funcionalidade dos watchers/nudge.

## Detalhes
Quando um run atinge o estado "done", os campos que são preenchidos com informações relacionadas ao run ativo (como actions por nó) ficam vazios. Isso ocorre porque a API não mantém uma referência ativa ao run, e os watchers/nudge param de religar o run. A UI que pendura um botão de ação em actions perde o botão exatamente no último passo, o que pode levar a uma experiência de usuário inesperada.

## Próximos passos
Para evitar esse problema, é necessário derivar o sinal de outra fonte (como o estado do nó e um arquivo de recibo) em vez de depender dos campos preenchidos pela API. Isso garantirá que os campos continuem sendo atualizados corretamente, mesmo quando o run atinge o estado "done".

## Conexões
- [[Design de Interface com Agente]]
