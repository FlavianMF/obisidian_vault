---
title: "Traycer status.txt não mostra o status do front matter"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, flows-editor]
candidate_id: "02f5b7d8"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Traycer status.txt não mostra o status do front matter

## Contexto
O status.txt do épico tem as colunas path kind bytes state title capturedAt comments. O status 0/1/2 do front matter não aparece, e capturedAt só existe em linhas html.

## Detalhes
Para provar que o Traycer leu uma edição em disco do status, é preciso olhar a UI.

## Próximos passos
- Verificar a UI para confirmar se o status do front matter está sendo exibido corretamente.
- Investigar por que o capturedAt só aparece em linhas html.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
