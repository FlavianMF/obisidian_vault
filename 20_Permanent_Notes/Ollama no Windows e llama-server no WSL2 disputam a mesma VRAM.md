---
title: "Ollama no Windows e llama-server no WSL2 disputam a mesma VRAM"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-dotfiles-rugged-falcon-8ca598960d3e]
candidate_id: "283326c4"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Ollama no Windows e llama-server no WSL2 disputam a mesma VRAM

## Contexto
Quando se tenta executar tanto o modelo do Ollama (`llama.cpp`) diretamente no WSL2 quanto o servidor `llama-server` (gerenciado por `bin/llm-serve`), ambos podem competir pela VRAM da GPU, levando a problemas de desempenho.

## Detalhes
- **Ollama.cpp**: Quando executado diretamente no WSL2, o modelo `keep_alive` do Ollama ocupa a VRAM da GPU (RTX 5050).
- **llama-server**: O servidor `llama-server` também pode tentar usar a VRAM da GPU, especialmente se não for gerenciado adequadamente.

## Armadilhas
- **VRAM Competição**: Ambos os processos podem competir pela mesma VRAM, resultando em desempenho subótimo ou até mesmo falha no sistema.
- **Perda de Desempenho**: O uso excessivo da VRAM pode levar a lentidão ou falhas no sistema.

## Próximos Passos
- **Desligar keep_alive**: Antes de iniciar o `llama-server`, é necessário desligar o `keep_alive` via `/api/generate keep_alive 0`.
- **Gerenciamento de VRAM**: Garantir que o `llama-server` esteja configurado para usar a VRAM da GPU corretamente, evitando conflitos com outros processos.

## Conexões
- [[Design de Interface com Agente]]
