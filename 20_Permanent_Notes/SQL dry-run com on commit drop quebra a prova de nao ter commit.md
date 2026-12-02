---
title: "SQL dry-run com on commit drop quebra a prova de nao ter commit"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, flv]
candidate_id: "65aef185"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# SQL dry-run com on commit drop quebra a prova de nao ter commit

# SQL dry-run com on commit drop quebra a prova de não ter commit

## Contexto
Durante um dry-run de uma consulta SQL, foi identificado um comportamento inesperado relacionado ao uso de `CREATE TEMP TABLE ... ON COMMIT DROP`. Este comando cria uma tabela temporária que é automaticamente descartada quando a transação é concluída.

## Detalhes
Ao realizar um dry-run da consulta, foi observado que o comando `CREATE TEMP TABLE ... ON COMMIT DROP` causou um erro ao ser executado. O erro ocorreu porque o comando `grep` falhou ao localizar a string "commit" na saída do dry-run, sugerindo que a transação não foi concluída.

A causa deste problema é que a tabela temporária foi descartada antes de a transação ser concluída, resultando em um rollback implícito. Isso significa que a consulta não terminou com um commit, o que contradiz a suposição inicial.

## Próximos passos
Para evitar este problema, é recomendado usar `CREATE TEMP TABLE` sem a opção `ON COMMIT DROP`. Dessa forma, a tabela temporária permanecerá disponível até que a transação seja concluída, permitindo que o comando `grep` localize a string "commit" corretamente.

Além disso, é importante revisar todas as consultas SQL que utilizam tabelas temporárias para garantir que não haja dependências inesperadas com a opção `ON COMMIT DROP`.

## Conexões
- [[Design de Interface com Agente]]
