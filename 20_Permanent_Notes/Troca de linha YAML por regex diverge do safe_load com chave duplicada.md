---
title: "Troca de linha YAML por regex diverge do safe_load com chave duplicada"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-stellar-beaver-475de3cf1b9e]
candidate_id: "e294edc0"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Troca de linha YAML por regex diverge do safe_load com chave duplicada

## Contexto
O problema ocorre quando se usa uma expressão regular para substituir a primeira linha 'status:' em um arquivo YAML, mas o PyYAML `safe_load` não reconhece corretamente o conteúdo após a modificação. Isso resulta em uma chave duplicada no YAML, que é ignorada pelo `safe_load`, causando comportamentos inesperados.

## Detalhes
- **Projeto**: traycer-stellar-beaver-475de3cf1b9e
- **Fonte**: agent
- **Contagem**: 1
- **Sessões**: 1
- **IDs de Sessão**: [21ac8fc9-fadd-40d5-bab1-1f1f3246bdab]

## Armadilhas
- Usar uma regex para substituir a primeira linha 'status:' pode levar a um conteúdo YAML inválido.
- O PyYAML `safe_load` ignora a última chave duplicada, resultando em comportamentos inesperados.

## Próximos passos
- Recuse o bloco de YAML que contém uma chave duplicada.
- Considere trocar a última ocorrência da chave 'status:' em vez de remover a primeira.

## Conexões
- [[Design de Interface com Agente]]
