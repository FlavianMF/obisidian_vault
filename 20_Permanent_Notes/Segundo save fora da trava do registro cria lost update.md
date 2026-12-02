---
title: "Segundo save fora da trava do registro cria lost update"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-mvp3]
candidate_id: "51a8a06c"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Segundo save fora da trava do registro cria lost update

## Contexto
O problema ocorre quando um registro é salvo pela primeira vez, tornando-se visível a outros processos. Se o código grava novamente sem aplicar a trava do registro (por exemplo, marcando como sincronizado após o create), um vigia em segundo plano pode carregar, avançar e gravar no meio. Isso resulta em um "lost update", onde o estado original é sobrescrito.

## Detalhes
- **Projeto**: traycer-mvp3
- **Origem**: agent
- **Ocorrências**: 1
- **Sessões**: 1
- **ID da Sessão**: 253d41ae-f940-40dd-9d74-1991d8f85104

## Armadilhas
- **Grave o follow-up sob a trava**: Ao gravar o follow-up, garanta que o registro esteja trava para evitar conflitos de concorrência.
- **Sincronize após o create**: Marque o registro como sincronizado após a criação para evitar que outros processos o modifiquem antes de serem concluídos.

## Próximos passos
- Implementar verificações adicionais para garantir que o registro esteja trava antes de qualquer gravação.
- Atualizar a documentação para refletir as práticas recomendadas para evitar lost updates.
- Realizar testes adicionais para validar a implementação das soluções sugeridas.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
