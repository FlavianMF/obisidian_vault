---
title: "Travar clock de memoria no maximo pode piorar o decode em GPU de notebook"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-dotfiles-clever-falcon-ce15281455b8]
candidate_id: "e29950b2"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Travar clock de memoria no maximo pode piorar o decode em GPU de notebook

# Travar clock de memória no máximo pode piorar o decode em GPU de notebook

## Contexto
Em um RTX 5050 Laptop com 8 GB GDDR7 e 65 W, foi observado que forçar a P0 state com o comando `nvidia-smi -lmc 12001` resulta em um colapso do clock de SM (Streaming Multiprocessor), levando à redução do decode. O desempenho em tokens por segundo (tok/s) caiu de 33,9 para 23,8 tok/s em 35 W.

## Detalhes
- **GPU**: RTX 5050 Laptop
- **Configuração**: 8 GB GDDR7, 65 W
- **Comando**: `nvidia-smi -lmc 12001`
- **Efeito**: Colapso do clock de SM, redução do decode, queda em tok/s

## Próximos passos
- Testar o desempenho com os clocks destravados.
- Investigar a influência do boost automático no P2 state (11001 MHz) para o desempenho.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
