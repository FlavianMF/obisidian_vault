---
title: "make flow-test falha com venv de outro projeto ativo"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, flows-editor]
candidate_id: "7f07504e"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# make flow-test falha com venv de outro projeto ativo

## Contexto
O problema ocorre quando o `make flow-test` é executado em um ambiente onde um `VIRTUAL_ENV` de outro projeto está ativo. Neste caso, o comando `python3` não inclui `pytest`, levando à falha do teste.

## Detalhes
- **Projeto**: flows-editor
- **Fonte**: agent
- **Resumo**: Passe `PYTHON=/usr/bin/python3` no `make` para evitar conflitos com `VIRTUAL_ENV`.

## Próximos passos
1. Modificar o `Makefile` para incluir a variável `PYTHON=/usr/bin/python3` no comando `flow-test`.
2. Testar a modificação para garantir que o problema seja resolvido.
3. Documentar a solução em um arquivo de README ou documentação do projeto.

## Conexões
- [[Design de Interface com Agente]]
