---
title: "Traycer: 'finished its turn without replying' é falso alarme"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, feat-traycer-context-sharing]
candidate_id: "294306cc"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Traycer: 'finished its turn without replying' é falso alarme

## Contexto
O agente filho encerra o turno ao esperar o agente de teste. O aviso do sistema aparece, mas a resposta chega depois com o responseId.

## Detalhes
- **Projeto**: feat-traycer-context-sharing
- **Fonte**: agent

## Armadilhas
- Não faça polling para verificar se a resposta chegou.
- Não reenvie a tarefa se a resposta já foi recebida.

## Próximos passos
- Verificar o fluxo de comunicação entre os agentes.
- Implementar uma verificação mais robusta da resposta recebida.

## Conexões
- [[Design de Interface com Agente]]
