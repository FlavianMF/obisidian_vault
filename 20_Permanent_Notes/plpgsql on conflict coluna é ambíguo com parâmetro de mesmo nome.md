---
title: "plpgsql: on conflict (coluna) é ambíguo com parâmetro de mesmo nome"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo]
candidate_id: "ab2dd2fc"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# plpgsql: on conflict (coluna) é ambíguo com parâmetro de mesmo nome

## Contexto
Em funções PL/pgSQL, ao usar a cláusula `ON CONFLICT` em uma operação de inserção, pode ocorrer um conflito se o valor do parâmetro for igual ao valor da coluna no banco de dados. Isso resulta em um erro 42702 (conflicto de exclusividade).

## Detalhes
Quando a função tem um parâmetro chamado `user_id` e a cláusula `ON CONFLICT` também usa `user_id`, ocorre uma ambiguidade. Para resolver isso, pode-se usar uma das seguintes abordagens:

1. **Usar `ON CONFLICT DO NOTHING` sem alvo**: Isso evita que a cláusula `ON CONFLICT` tente fazer nada em caso de conflito.
   ```sql
   INSERT INTO table_name (user_id, column2, column3)
   VALUES ($1, $2, $3)
   ON CONFLICT DO NOTHING;
   ```

2. **Usar `ON CONFLICT ON CONSTRAINT`**: Especifica a restrição de chave única ou exclusiva que deve ser verificada.
   ```sql
   INSERT INTO table_name (user_id, column2, column3)
   VALUES ($1, $2, $3)
   ON CONFLICT (constraint_name) DO NOTHING;
   ```

## Próximos passos
- Verificar se a restrição de chave única ou exclusiva (`constraint_name`) está corretamente definida no banco de dados.
- Testar as duas abordagens para garantir que elas resolvem o problema sem efeitos colaterais indesejados.

## Conexões
- [[Design de Interface com Agente]]
