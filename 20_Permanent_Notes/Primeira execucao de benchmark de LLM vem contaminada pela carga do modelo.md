---
title: "Primeira execucao de benchmark de LLM vem contaminada pela carga do modelo"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-dotfiles-clever-falcon-ce15281455b8]
candidate_id: "f77fd19a"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Primeira execucao de benchmark de LLM vem contaminada pela carga do modelo

## Contexto
Durante a execução de um benchmark de LLM, foi observado que a taxa de tokens (tok/s) na primeira execução foi significativamente menor (22,43 tok/s) em comparação com a segunda execução (36,20 tok/s). O clock de memória e o estado de performance eram idênticos entre as duas execuções.

## Detalhes
- **Primeira Execução**: 22,43 tok/s
- **Segunda Execução**: 36,20 tok/s
- **Diferença**: 1,61x (carga a frio)
- **Causa Suspeita**: A primeira execução foi contaminada pela carga do modelo.

## Próximos Passos
1. Descarte a primeira execução.
2. Execute novamente o benchmark com o modelo já residente para obter uma medição mais precisa.
3. Verifique se a telemetria confirma que a causa da diferença é a carga do modelo e não o hardware.

## Conexões
- [[Design de Interface com Agente]]
