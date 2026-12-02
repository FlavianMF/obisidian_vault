---
title: "Nota de projeto com status fora do enum reprova no sb doctor"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, 88b50838-0a1f-4510-b205-8a3e849f1a7b]
candidate_id: "72d057af"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Nota de projeto com status fora do enum reprova no sb doctor

## Contexto
Em 40_Projects, o status de um projeto deve ser um dos seguintes valores: active, archived, completed ou superseded. Qualquer outro valor, como "rascunho", gera um erro ao rodar o comando `sb.py doctor`.

## Detalhes
- **Projeto**: 88b50838-0a1f-4510-b205-8a3e849f1a7b
- **Fonte**: agent
- **Contagem**: 1
- **Sessões**: 1
- **IDs de Sessão**: f664c2ae-4cd2-4818-8d03-599b299c400b

## Próximos passos
Rode o comando `sb.py doctor` após gravar a nota para verificar se o status do projeto é válido.

## Conexões
- [[Design de Interface com Agente]]
