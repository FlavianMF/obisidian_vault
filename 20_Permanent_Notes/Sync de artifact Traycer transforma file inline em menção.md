---
title: "Sync de artifact Traycer transforma file:// inline em menção"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-webnar-iot-genai-noble-eagle-70041385f259]
candidate_id: "96f32c0c"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Sync de artifact Traycer transforma file:// inline em menção

## Contexto
Em artifacts markdown do Traycer, o texto inline `file://` seguido de `://` vira uma menção no sync do host.

## Detalhes
Quando você escreve `file://` em um artifact markdown do Traycer, o sistema interpreta isso como uma menção ao host. Para evitar que isso aconteça, você pode:

1. Escrever 'URL local file:' antes do caminho do arquivo.
2. Colocar o caminho do arquivo em bloco de código.

## Próximos passos
- Verificar se há outros artifacts markdown que possam estar afetados.
- Documentar esta prática para evitar problemas futuros.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
