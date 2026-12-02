---
title: "python do PATH aponta para venv de outro projeto"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, flows-editor]
candidate_id: "8e1accf9"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# python do PATH aponta para venv de outro projeto

## Contexto
No flows-editor, o comando `python` ou `pytest` do PATH está resolvendo para o virtual environment (venv) de outro projeto chamado `harness2`, em vez do venv do próprio projeto `flows-editor`.

## Detalhes
- **Projeto**: flows-editor
- **Comando afetado**: python, pytest
- **Resolução correta**: Use `.venv/bin/python -m pytest` para executar os testes no venv correto.

## Próximos passos
1. Verifique a configuração do PATH no flows-editor.
2. Certifique-se de que o venv do flows-editor está ativo antes de executar comandos.
3. Documente a resolução para evitar problemas futuros.

## Conexões
- [[Design de Interface com Agente]]
