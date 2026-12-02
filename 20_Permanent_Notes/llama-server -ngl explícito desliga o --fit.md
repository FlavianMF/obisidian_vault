---
title: "llama-server: -ngl explícito desliga o --fit"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-dotfiles-rugged-falcon-8ca598960d3e]
candidate_id: "7b34c5dd"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# llama-server: -ngl explícito desliga o --fit

# Contexto
No llama.cpp (fit.cpp), o comando `--fit` aborta quando `-ngl` difere do padrão `-1` ou quando `--n-cpu-moe`/-ot preenche `tensor_buft_overrides`. Com `-ngl 99` e sem `--n-cpu-moe`, um MoE maior que a VRAM não ganha offload automático.

# Detalhes
- **Arquivo**: llama.cpp (fit.cpp)
- **Comando**: `--fit`
- **Opção**: `-ngl`
- **Valor Padrão**: `-1`
- **Problema**: Quando `-ngl` é definido como `99` e `--n-cpu-moe` não está presente, o fit não realiza offload automático para MoE maior que a VRAM.

# Próximos passos
- Verificar se a definição de `-ngl` como `99` é necessária.
- Considerar a adição de uma opção para controlar o offload manualmente.
- Testar a implementação de offload manual para MoE maior que a VRAM.

## Conexões
- [[Design de Interface com Agente]]
