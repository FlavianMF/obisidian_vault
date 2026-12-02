---
title: "pgTAP throws_ok com SQLSTATE sem mensagem não prova privilégio"
type: trap
created: 2026-11-13
moc: "Design de Interface com Agente"
tags: [second-brain, triagem-noturna, trap, feat-prd2-3-onboarding]
source_inbox: "0986424c-pgtap-throws-ok-com-sqlstate-sem-mensagem-nao-prova-privileg.md"
tier: "L3"
score: 0.943
provenance: sb-nightly-triage
confidence: low
---

# pgTAP throws_ok com SQLSTATE sem mensagem não prova privilégio

Teste de que um papel não executa função usou throws_ok('42501'): a mutação grant execute sobreviveu porque a própria função levanta 42501. Prove privilégio com function_privs_are (array vazio), não pelo código de erro.

---
title: pgTAP throws_ok com SQLSTATE sem mensagem não prova privilégio
type: trap
tags: [pgtap, sqlstate, privilege, function_privs_are]
created: 2026-11-09
summary: Teste de que um papel não executa função usou throws_ok('42501'): a mutação grant execute sobreviveu porque a própria função levanta 42501. Prove privilégio com function_privs_are (array vazio), não pelo código de erro.
confidence: low

## Contexto
O candidato identificou um problema em um teste de integração usando pgTAP, onde o uso de `throws_ok('42501')` não foi capaz de provar que um papel não tem privilégio para executar uma função. A mutação `grant execute` sobreviveu porque a própria função levanta o erro `42501`.

## Detalhes
- **Teste**: O teste usou `throws_ok('42501')` para verificar se uma função levanta o erro `42501`.
- **Problema**: A mutação `grant execute` sobreviveu, indicando que o papel tem privilégio para executar a função.
- **Solução**: Prove privilégio com `function_privs_are (array vazio)` em vez de depender do código de erro.

## Próximos passos
- Revisar os testes existentes para garantir que não estejam usando `throws_ok('42501')` para verificar privilégios.
- Atualizar os testes para usar `function_privs_are (array vazio)` para provar a ausência de privilégio.
- Executar os testes atualizados para verificar se o problema foi resolvido.

## Conexões
- [[Design de Interface com Agente]]
