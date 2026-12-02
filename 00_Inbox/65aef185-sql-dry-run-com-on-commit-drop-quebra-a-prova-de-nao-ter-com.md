---
title: SQL dry-run com on commit drop quebra a prova de não ter commit
type: trap
tags: [sql, rollback, commit, temp-table]
created: 2026-11-09
summary: Prova 'SQL termina em rollback e não tem commit' por grep falha com create temp table ... on commit drop. Use temp table sem on commit drop: a sessão ou o rollback a descarta.
confidence: low
provenance: sb-nightly-triage
---

# SQL dry-run com on commit drop quebra a prova de não ter commit

## Contexto
Durante um dry-run de uma consulta SQL, foi identificado um comportamento inesperado relacionado ao uso de `CREATE TEMP TABLE ... ON COMMIT DROP`. Este comando cria uma tabela temporária que é automaticamente descartada quando a transação é concluída.

## Detalhes
Ao realizar um dry-run da consulta, foi observado que o comando `CREATE TEMP TABLE ... ON COMMIT DROP` causou um erro ao ser executado. O erro ocorreu porque o comando `grep` falhou ao localizar a string "commit" na saída do dry-run, sugerindo que a transação não foi concluída.

A causa deste problema é que a tabela temporária foi descartada antes de a transação ser concluída, resultando em um rollback implícito. Isso significa que a consulta não terminou com um commit, o que contradiz a suposição inicial.

## Próximos passos
Para evitar este problema, é recomendado usar `CREATE TEMP TABLE` sem a opção `ON COMMIT DROP`. Dessa forma, a tabela temporária permanecerá disponível até que a transação seja concluída, permitindo que o comando `grep` localize a string "commit" corretamente.

Além disso, é importante revisar todas as consultas SQL que utilizam tabelas temporárias para garantir que não haja dependências inesperadas com a opção `ON COMMIT DROP`.
