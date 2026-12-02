---
title: "pkill -f com padrão presente na própria linha de comando mata o shell"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo]
candidate_id: "187ae3ad"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# pkill -f com padrão presente na própria linha de comando mata o shell

## Contexto
O comando `pkill -f 'vmstat 2'` dentro de um script Bash que contém essa string casa com o próprio shell, resultando em um loop infinito e eventualmente no término do shell (exit 144).

## Detalhes
- **Comando**: `pkill -f 'vmstat 2'`
- **Problema**: O padrão `'vmstat 2'` é encontrado na própria linha de comando, causando um loop infinito.
- **Solução**: Use `pidof` ou `$!` para obter o PID do processo e então use `kill` para terminá-lo.
- **Alternativa**: Em versões do llama-server que não suportam `--no-mmap`, use `-lm none`. No entanto, este método pode esgotar a RAM do WSL2 sem swap.

## Próximos passos
1. Verificar se o padrão `'vmstat 2'` está presente na linha de comando.
2. Substituir `pkill -f 'vmstat 2'` por `kill $(pidof vmstat)` ou `kill $!`.
3. Testar a solução em um ambiente de desenvolvimento para garantir que o problema seja resolvido.
4. Documentar a solução e atualizar os scripts relevantes.

## Conexões
- [[Design de Interface com Agente]]
