---
title: "Cards do run por reconciliação com marca por card"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, flv]
candidate_id: "27aae0a6"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Cards do run por reconciliação com marca por card

## Contexto
O padrão descreve um mecanismo para sincronizar os cards em um Kanban com o estado atual de uma execução (run). O objetivo é garantir que apenas as mudanças relevantes nos cards sejam registradas e que a marca avance corretamente.

## Detalhes
O motor compara a key do estado (`estado#len(history)`) com os cards armazenados em `state[cards]`. Se a key do estado mudar, o motor regrava o card correspondente. O arrastar de um card pelo usuário é considerado válido até a próxima transição.

O gancho para este processo é definido em `_save/start_run/step`, não em `_to` (o reset do loop não chama `_to`). Em caso de falha na escrita, uma mensagem de log.warning é registrada e a marca não avança.

## Próximos passos
- Implementar o gancho em `_save/start_run/step`.
- Testar a sincronização dos cards em diferentes cenários.
- Adicionar tratamento para falhas de escrita e registro de log.

## Conexões
- [[Design de Interface com Agente]]
