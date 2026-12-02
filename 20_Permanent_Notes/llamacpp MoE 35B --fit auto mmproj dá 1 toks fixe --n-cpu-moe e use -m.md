---
title: "llama.cpp MoE 35B: --fit auto + mmproj dá 1 tok/s; fixe --n-cpu-moe e use -m"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo]
candidate_id: "e341fb9d"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# llama.cpp MoE 35B: --fit auto + mmproj dá 1 tok/s; fixe --n-cpu-moe e use -m

## Contexto
Durante a execução do modelo Qwen3.6-35B-A3B no RTX 5050 8GB, foi observado que o uso de `--fit auto` com `mmproj` resultava em uma taxa de tokenização de apenas 1,07 tok/s. A tentativa de ajustar os parâmetros usando `-m <gguf> -ngl 99 --n-cpu-moe 30 -fit off` aumentou a taxa de tokenização para entre 9 a 14 tok/s.

## Detalhes
- **Modelo**: Qwen3.6-35B-A3B
- **Hardware**: RTX 5050 8GB
- **Software**: llama.cpp
- **Comandos**: 
  - `-hf` com `--fit auto`
  - `-m <gguf> -ngl 99 --n-cpu-moe 30 -fit off`
- **Resultados**:
  - Com `--fit auto`: 1,07 tok/s
  - Com ajustes: 9 a 14 tok/s

## Armadilhas
- O gargalo real é o RAM do WSL2, com page cache em thrash e bi alto no vmstat. A taxa de tokenização pode ser influenciada por problemas de memória virtual.

## Próximos passos
- Medir a performance do modelo antes de descartar qualquer ajuste.
- Investigar as configurações do WSL2 para otimizar o uso de RAM.

## Conexões
- [[Design de Interface com Agente]]
