---
title: "flows-editor: motor aceita recibo -pr.md só por existir"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, flows-editor]
candidate_id: "a6e2bee4"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# flows-editor: motor aceita recibo -pr.md só por existir

## Contexto
O motor do `flows-editor` aceitava a fase "pr" como concluída (`done`) quando apenas o arquivo de recibo `-pr.md` existia, mesmo que o estado (`State`) estivesse definido como `BLOCKED`.

## Detalhes
- **Projeto**: flows-editor
- **Fonte**: agent
- **Commit**: 51f9e90
- **Arquivo**: -pr.md

O problema ocorria porque o motor não realizava uma validação adequada do conteúdo do arquivo de recibo, aceitando-o como válido apenas pela sua existência.

## Próximos passos
- Validar o conteúdo do arquivo `-pr.md` antes de considerar a fase "pr" como concluída.
- Implementar testes para garantir que o motor não aceite a fase "pr" com base na existência do arquivo, mas sim em seu conteúdo.

## Conexões
- [[Design de Interface com Agente]]
