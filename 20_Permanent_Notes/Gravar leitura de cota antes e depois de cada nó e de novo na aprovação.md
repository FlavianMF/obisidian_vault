---
title: "Gravar leitura de cota antes e depois de cada nó, e de novo na aprovação"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, fix-flows-t8-defects]
candidate_id: "7115c897"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Gravar leitura de cota antes e depois de cada nó, e de novo na aprovação

## Contexto
Para medir o custo por fase de um agente, é necessário monitorar as limitações de taxa (rate_limits) em diferentes intervalos de tempo (5h, 7d) e no momento da criação do filho. Além disso, é importante verificar essas limitações novamente na aprovação, especialmente em nós com parada humana, onde o filho pode ter trabalhado posteriormente.

## Detalhes
- **Antes de criar o filho**: Gravar os valores de rate_limits (5h, 7d, updated_at).
- **Ao fim do turno**: Gravar novamente os valores de rate_limits.
- **Nós com parada humana**: Ler os valores de rate_limits novamente na aprovação.
- **Indicação de cache**: Se o valor de updated_at for igual nas duas leituras, indica que a informação foi obtida do cache do CLI.

## Próximos passos
- Implementar a gravação dos rate_limits antes e depois da criação do filho.
- Adicionar a verificação dos rate_limits na aprovação, especialmente em nós com parada humana.
- Testar a implementação para garantir que o valor de updated_at seja usado corretamente para identificar cache.

## Conexões
- [[Design de Interface com Agente]]
