---
title: Travar clock de memória no máximo pode piorar o decode em GPU de notebook
type: trap
tags: [gpu, clock, performance, traycer]
created: 2026-11-09
summary: Em RTX 5050 Laptop (8 GB GDDR7, 65 W), forçar P0 com nvidia-smi -lmc 12001 colapsa o clock de SM e reduz o decode.
confidence: low
provenance: sb-nightly-triage
---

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
