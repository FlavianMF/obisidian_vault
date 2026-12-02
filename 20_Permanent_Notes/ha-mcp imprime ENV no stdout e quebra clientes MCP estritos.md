---
title: "ha-mcp imprime [ENV] no stdout e quebra clientes MCP estritos"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-dotfiles-control-pc]
candidate_id: "4ae30bd9"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# ha-mcp imprime [ENV] no stdout e quebra clientes MCP estritos

## Contexto
O problema ocorre em `ha_mcp/config.py`, onde uma linha `print('[ENV] ...')` é executada ao importar o módulo. Isso afeta clientes Go (Gemini/Antigravity) e Claude Code, causando erros de parsing.

## Detalhes
- **Arquivo**: ha_mcp/config.py
- **Linha**: `print('[ENV] ...')`
- **Impacto**: Cliente Go falha com 'invalid character E looking for beginning of value'; Claude Code ignora a linha.
- **Correção**: Implementar um wrapper que filtra o stdout usando `grep --line-buffered '^{'` (homeassistant/ha-mcp-stdio.sh).

## Próximos passos
- Implementar e testar o wrapper `ha-mcp-stdio.sh`.
- Atualizar a documentação para refletir a correção.
- Verificar se a correção afeta outros clientes ou módulos.

## Conexões
- [[Design de Interface com Agente]]
