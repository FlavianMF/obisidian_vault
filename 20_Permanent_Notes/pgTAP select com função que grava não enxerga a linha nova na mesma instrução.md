---
title: "pgTAP: select com função que grava não enxerga a linha nova na mesma instrução"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo]
candidate_id: "05d95045"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# pgTAP: select com função que grava não enxerga a linha nova na mesma instrução

## Contexto
Durante a execução de testes com pgTAP, foi observado um comportamento inesperado onde uma consulta `select` que depende de uma função que insere novas linhas no banco de dados retorna `null` para a linha recém-inserida na mesma instrução.

## Detalhes
A consulta em questão é:
```sql
select (select col from t where id = f_que_insere())
```
A função `f_que_insere()` insere uma nova linha na tabela `t`. No entanto, a consulta retorna `null` para a linha recém-inserida.

## Próximos passos
1. **Grave o valor retornado pela função**: Utilize o comando `\gset` para gravar o valor retornado pela função em uma variável.
   ```sql
   select f() as x \gset
   ```
2. **Leia o valor gravado**: Acesse o valor gravado na variável `x`.
   ```sql
   select :x
   ```

Este método garante que você consiga acessar a linha recém-inserida, evitando o problema do snapshot anterior.

## Conexões
- [[Design de Interface com Agente]]
