---
title: "Mockup em iframe que cresce com o conteúdo não dispara @media de celular"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-obisidian-vault-visual]
candidate_id: "861d1824"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Mockup em iframe que cresce com o conteúdo não dispara @media de celular

## Contexto
Num frame de artifact (Traycer), um toggle de largura num wrapper não ativa media queries.

## Detalhes
O problema ocorre porque o iframe cresce com o conteúdo, causando que o `position: fixed` do wrapper fique fora da tela. Para resolver, é necessário usar container queries (@container) no wrapper do mockup e traduzir para @media no CSS real.

## Próximos passos
- Implementar container queries (@container) no wrapper do mockup.
- Traduzir as container queries para @media no CSS real.
- Testar o comportamento em diferentes tamanhos de tela.

## Conexões
- [[Design de Interface com Agente]]
