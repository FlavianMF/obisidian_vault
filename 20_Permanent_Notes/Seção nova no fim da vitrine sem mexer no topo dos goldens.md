---
title: "Seção nova no fim da vitrine sem mexer no topo dos goldens"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, feat-prd2-2-auth]
candidate_id: "b18a732e"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Seção nova no fim da vitrine sem mexer no topo dos goldens

## Contexto
A necessidade é adicionar uma nova seção ao final de uma vitrine, garantindo que os elementos "golden" (padronizados) não sejam afetados.

## Detalhes
1. **Prova de crescimento dos goldens**: Recortar o topo da vitrine com a altura antiga e comparar com AE=0 (ImageMagick) para verificar se os goldens antigos cresceram apenas no fim.
2. **Correção de invasão de espaço**: Se o título da nova seção invadir o respiro final, adicionar um padding superior à seção nova.

## Próximos passos
- Realizar a prova de crescimento dos goldens usando ImageMagick.
- Ajustar o padding superior da seção nova se necessário.

## Conexões
- [[Design de Interface com Agente]]
