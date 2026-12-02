---
title: "Não escrever marcadores ChatML em /v1/chat/completions"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-dotfiles-control-pc]
candidate_id: "9048765d"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Não escrever marcadores ChatML em /v1/chat/completions

## Contexto
Llama-server utiliza o chat template do GGUF para o endpoint OpenAI, o que pode resultar em duplicação de marcadores nas mensagens. Além disso, o ChatML literal só é aplicável no endpoint cru `/completion`.

## Detalhes
- **Llama-server**: Aplica o chat template do GGUF no endpoint OpenAI.
- **Manual nas mensagens**: Duplica marcadores nas mensagens.
- **ChatML literal**: Só é aplicável no endpoint cru `/completion`.

## Próximos passos
- Verificar a implementação do chat template no Llama-server.
- Investigar como evitar a duplicação de marcadores nas mensagens.
- Testar o uso do ChatML literal no endpoint cru `/completion`.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
