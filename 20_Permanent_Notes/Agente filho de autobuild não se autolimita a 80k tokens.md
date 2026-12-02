---
title: "Agente filho de autobuild não se autolimita a 80k tokens"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, autobuild-vault]
candidate_id: "9d23b29f"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Agente filho de autobuild não se autolimita a 80k tokens

## Contexto
No projeto `autobuild-vault`, os agentes Traycer, Generator e Evaluator estão configurados para processar grandes quantidades de dados. No entanto, esses agentes passaram de 220k tokens sem notificar o Planner, resultando em um uso excesivo de tokens.

## Detalhes
- **Agentes envolvidos**: Traycer, Generator e Evaluator.
- **Problema**: Excesso de tokens (220k) sem aviso ao Planner.
- **Medição do contexto**: O Planner mede o contexto pelo último uso do JSONL da sessão, considerando input, cache_read e cache_create.
- **Relançamento do papel**: O Planner relança o papel com o arquivo de estado atualizado.

## Armadilhas
- **Uso excesivo de tokens**: Isso pode levar a limitações no uso de recursos e custos elevados.
- **Desalinhamento entre agentes**: Os agentes podem não estar se comunicando adequadamente, resultando em duplicação de trabalho ou falta de coordenação.

## Próximos passos
- **Revisão de configurações**: Verificar as configurações dos agentes para garantir que estejam limitados a 80k tokens.
- **Integração de monitoramento**: Implementar um sistema de monitoramento para alertar sobre o uso excesivo de tokens.
- **Coordenação entre agentes**: Estabelecer protocolos de comunicação entre os agentes para evitar duplicação de trabalho.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
