---
title: "pkill -f / npm install paralelo matam a própria sessão"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-stellar-beaver-475de3cf1b9e]
candidate_id: "609d6e35"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# pkill -f / npm install paralelo matam a própria sessão

## Contexto
O comando `pkill -f` mata processos que correspondem ao padrão fornecido. No contexto de uma sessão do shell, isso pode encerrar a própria sessão se o padrão corresponder à linha de comando em execução.

## Detalhes
- **Comando**: `pkill -f / npm install paralelo`
- **Efeito**: Mata a sessão do shell, encerrando-a com código de saída 144.
- **Diagnóstico**: Use `ss -ltnp` para identificar o PID do processo em execução e evitar que ele seja morto.
- **Prevenção**: Evite travamento de dois `npm install` no mesmo `node_modules`. Rode um só com `setsid nohup`.

## Próximos passos
1. Verifique se o padrão `/ npm install paralelo` está sendo usado em algum processo.
2. Use `ss -ltnp` para identificar e monitorar processos em execução.
3. Execute `npm install` com `setsid nohup` para evitar travamento.

## Conexões
- [[Design de Interface com Agente]]
