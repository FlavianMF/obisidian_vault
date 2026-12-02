---
title: "Reset de loop num motor de fluxo precisa de nova base para as saídas"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, flows-editor]
candidate_id: "b0e8b87c"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Reset de loop num motor de fluxo precisa de nova base para as saídas

## Contexto
No projeto `flows-editor`, há um problema relacionado ao comportamento dos nós automáticos e manuais durante o reset de um loop. Os nós automáticos requerem uma saída alterada desde a última iteração, enquanto os nós manuais aceitam a saída da iteração anterior se o arquivo existe.

## Detalhes
- **Tipo**: Trap
- **Projeto**: flows-editor
- **Fonte**: agent
- **Contagem**: 1
- **Sessões**: 1
- **IDs de sessão**: [0a7b6cbd-9fe7-4dc1-b213-f4d845618242]

## Armadilhas
- Os nós manuais podem aceitar a saída da iteração anterior, o que pode levar a inconsistências.
- A ausência de uma nova base para as saídas após o reset pode resultar em comportamentos imprevisíveis.

## Próximos passos
- Implementar a gravação da assinatura no reset e exigir mudança para os nós automáticos.
- Proibir o uso de nós manuais dentro do subgrafo do loop para evitar inconsistências.

## Conexões
- [[Design de Interface com Agente]]
