---
title: "Variaveis do Ollama no zsh do WSL2 nao afetam o servidor do Windows"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-dotfiles-clever-falcon-ce15281455b8]
candidate_id: "debc4240"
tier: "L3"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Variaveis do Ollama no zsh do WSL2 nao afetam o servidor do Windows

## Contexto
O problema ocorre quando se tenta configurar variáveis de ambiente do Ollama no zsh do WSL2, mas elas não têm efeito no servidor do Windows onde o Ollama está rodando.

## Detalhes
Se o Ollama estiver sendo executado no host Windows, exportar variáveis como `OLLAMA_*` no zsh do WSL2 não terá impacto. Para resolver isso, é necessário definir as variáveis usando `setx`, sair pelo ícone da bandeja do Windows e reabrir o terminal.

Para confirmar que as variáveis foram corretamente definidas, use `OLLAMA_DEBUG=1` e procure por `flash_attention=true`.

## Próximos passos
- Verificar se as variáveis estão sendo definidas corretamente no WSL2.
- Testar a configuração no servidor do Windows.
- Atualizar o repositório de dotfiles para incluir as correções necessárias.

## Conexões
- [[Design de Interface com Agente]]
