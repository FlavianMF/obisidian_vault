---
title: "raise em RPC do PostgREST desfaz a gravacao de uma falha que precisa persistir"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-cosmic-wombat-0e033100fc43]
candidate_id: "8797dcca"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# raise em RPC do PostgREST desfaz a gravacao de uma falha que precisa persistir

## Contexto
Num comando Supabase, a utilização de `raise` desfaz a transação inteira. Isso significa que qualquer operação que tenha sido realizada até o momento será revertida, incluindo contagens de tentativas erradas (rate limit), exclusões de conta e eventos de bloqueio.

## Detalhes
Esses caminhos devolvem o código `dominio.motivo` no corpo da resposta, sem a necessidade de usar `raise`. A intenção é que essas informações sejam persistidas, mas a transação é revertida devido à utilização de `raise`.

## Próximos passos
Prove com uma mutação que troca o retorno por `raise`, verificando se a transação não é mais revertida e as informações são corretamente persistidas.

## Conexões
- [[Design de Interface com Agente]]
