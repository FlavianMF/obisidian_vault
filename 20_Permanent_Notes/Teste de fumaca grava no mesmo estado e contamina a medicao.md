---
title: "Teste de fumaca grava no mesmo estado e contamina a medicao"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, autobuild-harness-tokens-vault]
candidate_id: "154026a9"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Teste de fumaca grava no mesmo estado e contamina a medicao

## Contexto
Durante as sessões headless de teste, foi observado que os arquivos `.used` foram gravados no mesmo diretório de estado das sessões reais. Isso resultou em três dessas sessões sendo incorretamente identificadas como uso real durante a análise.

## Detalhes
- **Projeto**: autobuild-harness-tokens-vault
- **Origem**: agent
- **Contagem**: 1
- **Sessões**: 1
- **IDs de Sessão**: 
  - cc89f576-ae4f-4759-bcc3-88cd54feb4f9

## Armadilhas
- As sessões headless de teste estão gravando no mesmo diretório de estado que as sessões reais, o que pode levar a contaminação dos dados de uso real.

## Próximos passos
- Marque ou isole o estado de sessões de teste para evitar a contaminação dos dados de uso real.
- Revisar e ajustar os processos de gravação das sessões headless para garantir que não interfiram com as sessões reais.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
