---
title: "Decode de LLM usa MMVQ sem Tensor Core; prefill usa MMQ int8"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, traycer-dotfiles-clever-falcon-ce15281455b8]
candidate_id: "380891d2"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Decode de LLM usa MMVQ sem Tensor Core; prefill usa MMQ int8

## Contexto
No projeto `traycer-dotfiles-clever-falcon-ce15281455b8`, foi observado que no código `llama.cpp`, a configuração `MMVQ_MAX_BATCH_SIZE=8` influencia significativamente o desempenho do sistema. Especificamente, lote 1 (geração de token) utiliza a função `mul_mat_vec_q` sem Tensor Core, sendo limitado pela banda de memória. Para lotes acima de 8, o sistema usa a função `MMQ` com MMA inteiro int8 (`turing_mma_available`).

## Detalhes
- **MMVQ**: Utilizado para lote 1 (geração de token), sem Tensor Core, limitado pela banda de memória.
- **MMQ int8**: Utilizado para lotes acima de 8, otimizando o uso da GPU com MMA inteiro int8.
- **Tensor Core**: A otimização de Tensor Core e FP4 melhora o desempenho do `prefill`, mas não afeta diretamente o throughput de geração de tokens (`tok/s`).

## Próximos passos
- Realizar testes adicionais com diferentes valores de `MMVQ_MAX_BATCH_SIZE`.
- Investigar a possibilidade de combinar Tensor Core e MMQ int8 para otimizar ainda mais o desempenho.
- Documentar os resultados dos testes para futuras referências.

## Conexões
- [[Design de Interface com Agente]]
