---
title: "Cobertura do observe e baixa para medir uso do vault"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, autobuild-harness-tokens-vault]
candidate_id: "f1876fd2"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Cobertura do observe e baixa para medir uso do vault

## Contexto
O projeto `autobuild-harness-tokens-vault` utiliza o log `observe` para monitorar o uso do Vault. No entanto, a cobertura de logs é limitada a apenas 22 de 614 sessões elegíveis.

## Detalhes
- **Cobertura de Logs**: 22 de 614 sessões elegíveis.
- **Filtros Não Aplicáveis**:
  - Número de chamadas de ferramenta.
  - cwd dentro do vault.
  - Subagente.

## Próximos Passos
- Verificar a cobertura completa dos logs `observe`.
- Ajustar a análise para considerar todas as sessões elegíveis.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
