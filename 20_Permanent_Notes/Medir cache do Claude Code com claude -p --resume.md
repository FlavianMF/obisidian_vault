---
title: "Medir cache do Claude Code com claude -p --resume"
type: concept
created: 2026-11-13
moc: "Design de Interface com Agente"
tags: [claude, cache, research, effort]
source_inbox: "0514b366-medir-cache-do-claude-code-com-claude-p-resume.md"
tier: "L1"
score: 0.823
provenance: sb-nightly-triage
confidence: low
---

# Medir cache do Claude Code com claude -p --resume

Para testar efeito de esforço ou config no cache: rode 4 turnos com claude -p --session-id/--resume e --output-format json, variando só o parâmetro no turno 3. Leia effort, perTurnEffort e usage.cache_read/cache_creation no JSONL de ~/.claude/projects. Inclua um modelo de controle negativo. Descarte casos naturais com pausa acima do TTL do cache.

# Medir cache do Claude Code com claude -p --resume

## Contexto
O objetivo é medir o impacto do cache no desempenho do Claude Code ao variar parâmetros específicos. Isso envolve testar diferentes configurações para entender como elas afetam a eficiência e a utilização do cache.

## Detalhes
1. **Execução dos turnos**:
   - Execute 4 turnos usando o comando `claude -p --session-id/--resume`.
   - Variar apenas o parâmetro no terceiro turno para observar a diferença.

2. **Formato de saída**:
   - Use `--output-format json` para obter os resultados em formato JSONL.

3. **Análise dos dados**:
   - Leia os campos `effort`, `perTurnEffort` e `usage.cache_read/cache_creation` no arquivo JSONL gerado em `~/.claude/projects`.

4. **Controle negativo**:
   - Inclua um modelo de controle negativo para comparar os resultados.

5. **Descarte de casos naturais**:
   - Descarte os casos onde a pausa é superior ao TTL do cache.

## Próximos passos
- Executar os turnos conforme descrito.
- Analisar os dados obtidos.
- Comparar os resultados com o controle negativo.
- Documentar os insights e ajustes necessários.

## Conexões
- [[Design de Interface com Agente]]
