---
title: "Medição por evento: excluir sessões sem arquivo de evento conditiona no desfecho"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, autobuild-harness-tokens-vault]
candidate_id: "a93c9c1f"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Medição por evento: excluir sessões sem arquivo de evento conditiona no desfecho

## Contexto
O hook em questão é responsável pela gravação do uso do sistema apenas quando ocorre um evento específico, como leitura (read) ou busca (search). No entanto, essa abordagem pode resultar em um denominador zero para a medição de P(read), pois sessões sem arquivo de evento são excluídas.

## Detalhes
- **Hook**: Grava o uso do sistema apenas quando ocorre um evento.
- **Denominador**: Sessões com arquivo de evento.
- **Problema**: Excluir sessões sem arquivo de evento infla P(read).
- **Proposta**: Use todas as sessões com injeção como denominador e confirme com o transcript se as sessões são reais.

## Próximos passos
1. Implementar a modificação para usar todas as sessões com injeção como denominador.
2. Recolher dados usando a nova abordagem.
3. Comparar os resultados com o transcript para confirmar a validade das sessões.

## Conexões
- [[Design de Interface com Agente]]
