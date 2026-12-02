---
title: "Estado failed do nó não existe em repouso no motor"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, flows-editor]
candidate_id: "4d41e175"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Estado failed do nó não existe em repouso no motor

## Contexto
No flows-editor, o Runner deixa o nó em estado failed no meio de uma repetição. Isso ocorre quando o nó não consegue completar sua tarefa normalmente.

## Detalhes
- **Fixture de contrato**: Para simular um estado failed, é necessário editar manualmente o JSON do run pelo RunStore.
- **Teste de running**: Para testar a funcionalidade de running, é necessário spawnar um no-op (no-operation), pois o spawn síncrono nunca devolve o drive com filho ativo.

## Próximos passos
- Investigar a causa raiz do estado failed.
- Implementar uma solução para evitar que o nó entre em estado failed durante a repetição.
- Atualizar a documentação para refletir as novas práticas de teste.

## Conexões
- [[Design de Interface com Agente]]
