---
title: "Transcript do pai não mostra os tool_use do subagente no Claude Code"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, feat-traycer-context-sharing]
candidate_id: "22904a7e"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Transcript do pai não mostra os tool_use do subagente no Claude Code

# Contexto
O Claude Code grava cada subagente em `<sessão>/subagents/agent-*.jsonl`, com `agentType` no `.meta.json`. O JSONL do pai contém apenas o `tool_use Agent` com `description`, `model`, `prompt` e `subagent_type`. O hook Stop que lê o transcript do pai não vê essas informações adicionais.

# Detalhes
- **Arquivos afetados**: `<sessão>/subagents/agent-*.jsonl`, `.meta.json`
- **Problema**: O hook Stop não captura informações sobre o git commit e o Write do subagente.
- **Efeito**: O subagente não é reconhecido como ter feito um git-ops real, apenas rodando `git status`.

# Próximos passos
1. Revisar a implementação do hook Stop para incluir informações adicionais sobre o subagente.
2. Verificar se os arquivos em `<sessão>/subagents/` são lidos corretamente quando o gatilho depende do que o subagente fez.
3. Atualizar a documentação para refletir as mudanças necessárias.

## Conexões
- [[Design de Interface com Agente]]
