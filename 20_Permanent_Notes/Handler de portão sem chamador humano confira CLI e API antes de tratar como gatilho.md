---
title: "Handler de portão sem chamador humano: confira CLI e API antes de tratar como gatilho"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, dotfiles]
candidate_id: "1fb35717"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Handler de portão sem chamador humano: confira CLI e API antes de tratar como gatilho

## Contexto
No flows-editor, o método `reject_gate` (localizado em `engine/runner.py`) só tinha chamador em testes. Isso significa que o critério de pronto que depende de recusa humana fica inalcançável. Ao especificar um gatilho em um handler do motor, é necessário verificar os chamadores em `cli.py` e `server/app.py`.

## Detalhes
- **Arquivo**: `engine/runner.py`
  - **Método**: `reject_gate`
  - **Chamador**: Apenas em testes

- **Arquivos a verificar**:
  - `cli.py`
  - `server/app.py`

## Próximos passos
1. Verificar os chamadores de `reject_gate` em `engine/runner.py`.
2. Pesquisar por chamadas a `reject_gate` em `cli.py` e `server/app.py`.
3. Atualizar o handler do motor para considerar os chamadores encontrados.

## Conexões
- [[Design de Interface com Agente]]
