---
title: "pgTAP throws_ok 42501 sem mensagem não prova falta de EXECUTE"
type: concept
created: 2026-11-13
moc: "Design de Interface com Agente"
tags: [pgtap, security, definer, grant, execute]
source_inbox: "66792cbb-pgtap-throws-ok-42501-sem-mensagem-nao-prova-falta-de-execut.md"
tier: "L3"
score: 0.957
provenance: sb-nightly-triage
confidence: low
---

# pgTAP throws_ok 42501 sem mensagem não prova falta de EXECUTE

Em função security definer que levanta o próprio 42501 (status.not_authenticated), throws_ok(sql, '42501', null) como anon passa mesmo com grant execute a anon. Use function_privs_are ou a mensagem 'permission denied for function X'.

# pgTAP throws_ok 42501 sem mensagem não prova falta de EXECUTE

## Contexto
Em função security definer que levanta o próprio 42501 (status.not_authenticated), throws_ok(sql, '42501', null) como anon passa mesmo com grant execute a anon. Use function_privs_are ou a mensagem 'permission denied for function X'.

## Detalhes
- **Projeto**: outlet_promo-ev-prd2-3
- **Fonte**: agent
- **Ocorrências**: 1
- **Sessões**: 1
- **ID da Sessão**: 20bc1966-1a34-44cf-9d3d-06440a6c4393

## Armadilhas
- Usar throws_ok(sql, '42501', null) como anon para verificar falta de EXECUTE em função security definer pode falhar.
- A mensagem 'permission denied for function X' deve ser usada para validar permissões corretamente.

## Próximos passos
- Revisar as asserções 25 e 26 do sprint 3a do outlet_promo (M13).
- Implementar verificações adicionais usando function_privs_are.

## Conexões
- [[Design de Interface com Agente]]
