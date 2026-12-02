---
title: "allow_fp16_accumulation do PyTorch não afeta llama.cpp nem Ollama"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-dotfiles-clever-falcon-ce15281455b8]
candidate_id: "a7698a4b"
tier: "L3"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# allow_fp16_accumulation do PyTorch não afeta llama.cpp nem Ollama

## Contexto
A flag `torch.backends.cuda.matmul.allow_fp16_accumulation` é usada para controlar a precisão de ponto flutuante na multiplicação matricial no PyTorch. No entanto, essa flag só afeta o cuBLAS do PyTorch.

## Detalhes
- **PyTorch**: A flag `allow_fp16_accumulation` só atua no cuBLAS do PyTorch.
- **llama.cpp**: O llama.cpp já usa `CUBLAS_COMPUTE_16F` por padrão (em `ggml-cuda.cu:1451`) e a opção `prefer_f32_output` exclui Blackwell (em `:1565`).
- **Ollama**: Ollama roda o runner `llamacpp`, então a flag `allow_fp16_accumulation` tem ganho zero em inferência GGUF.

## Próximos passos
Verifique no código-fonte antes de planejar ganhos em cima dessa flag.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
