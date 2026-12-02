---
title: "sb usage report mostra 0 estouros porque usage/ não cobre sessões antigas"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, relatorio]
candidate_id: "571579cf"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# sb usage report mostra 0 estouros porque usage/ não cobre sessões antigas

## Contexto
O relatório de uso do Second Brain (SB) indica que não há estouros registrados, mas isso pode ser um engano devido à falta de dados em sessões antigas.

## Detalhes
- **Data do relatório**: 2026-11-09
- **Tipo**: trap
- **Projeto**: relatorio
- **Fonte**: agent
- **Contagem**: 1
- **Sessões**: 1
- **IDs de sessão**: [ea7409d8-aafd-4735-9a3c-3ba9b28e3899]

## Armadilhas
- O arquivo de uso em `~/.local/state/second-brain/usage` não contém dados para sessões anteriores à data de início do registro (2026-10-29).
- Tratar 0 estouros como não medidos pode levar a uma interpretação incorreta do uso do SB.

## Próximos passos
- Validar o detector de limites de uso no transcript 51d8e47c.
- Investigar a causa da falta de dados em sessões antigas.
- Atualizar o sistema para incluir dados de sessões anteriores na contagem de estouros.

## Conexões
- [[Design de Interface com Agente]]
