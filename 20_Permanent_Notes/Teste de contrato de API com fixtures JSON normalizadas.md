---
title: "Teste de contrato de API com fixtures JSON normalizadas"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, flows-editor]
candidate_id: "caaa0f23"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Teste de contrato de API com fixtures JSON normalizadas

## Contexto
O objetivo é implementar um motor real para testes de contratos de API que utilize fixtures JSON normalizadas. O motor deve ser capaz de gerar dados fakes, normalizar valores voláteis (como `run_id`, `repo`, horários e IDs) por chaves fixas, comparar o JSON inteiro e regravar a fixture se necessário. Se a fixture estiver ausente, o teste deve falhar.

## Detalhes
- **Motor real sobre fake do CLI**: Utiliza um motor real para gerar dados fakes.
- **Normalizador de valores voláteis**: Substitui valores voláteis por chaves fixas (ex: `run_id` -> `RUN_ID`, `repo` -> `REPO`, etc.).
- **Comparação JSON inteiro**: Compara o JSON gerado com a fixture normalizada.
- **Regravação da fixture**: Se `UPDATE_API_FIXTURES=1`, a fixture é regravada.
- **Fixture ausente**: Se a fixture estiver ausente, o teste falha.
- **Estado sem repouso (failed)**: O estado do teste é marcado como "failed" se houver edição no `RunStore`.

## Próximos passos
1. Implementar o motor real para gerar dados fakes.
2. Desenvolver o normalizador de valores voláteis.
3. Implementar a comparação JSON inteira.
4. Adicionar a lógica para regravar a fixture se necessário.
5. Implementar a verificação da existência da fixture e a falha do teste se ausente.
6. Atualizar o estado do teste no `RunStore` em caso de edição.

## Conexões
- [[Design de Interface com Agente]]
