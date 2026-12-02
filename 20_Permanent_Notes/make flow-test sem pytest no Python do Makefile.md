---
title: "make flow-test sem pytest no Python do Makefile"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-mvp4-5]
candidate_id: "2bf8549d"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# make flow-test sem pytest no Python do Makefile

## Contexto
Em flows-editor, ao executar `make flow-test`, ocorre um erro porque o Python especificado no Makefile não possui a biblioteca `pytest` instalada.

## Detalhes
O problema é que o Python usado pelo Makefile não tem `pytest` instalado. Para resolver isso, é necessário usar o Python virtual environment (venv) criado para o projeto, que contém `pytest`.

A solução é executar o comando a seguir:
```sh
.venv/bin/python -m pytest -q
```

## Próximos passos
- Verificar se o Makefile foi atualizado para usar o Python virtual environment corretamente.
- Testar novamente `make flow-test` após a atualização do Makefile.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
