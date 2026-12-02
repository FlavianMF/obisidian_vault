---
title: "Modelos Ollama do opencode vivem na config do Windows, não na do WSL"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-dotfiles-fierce-swan-fdccca4c6a39]
candidate_id: "82b41c31"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Modelos Ollama do opencode vivem na config do Windows, não na do WSL

# Contexto

O candidato relata um problema relacionado à configuração dos modelos Ollama no OpenCode, especificamente em relação ao uso do Windows Subsystem for Linux (WSL).

# Detalhes

- **Provider Ollama**: O provider ollama não está configurado no arquivo `opencode.json` do WSL.
- **Localização Correta**: O arquivo `opencode.jsonc` contendo a configuração do provider ollama está localizado em `/mnt/c/Users/User/.config/opencode/`.
- **Problema de Conexão**: Ao tentar acessar o Ollama via `localhost:11434` no WSL, ocorre um problema de conexão.
- **Solução**: Use o gateway IP para acessar o Ollama ou configure `networkingMode=mirrored`.
- **Observação**: O gateway IP pode mudar ao reiniciar o WSL.

# Próximos Passos

1. Verificar a configuração do gateway IP.
2. Atualizar o arquivo `opencode.jsonc` no Windows para incluir o provider ollama.
3. Testar a conexão novamente usando o gateway IP ou `networkingMode=mirrored`.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
