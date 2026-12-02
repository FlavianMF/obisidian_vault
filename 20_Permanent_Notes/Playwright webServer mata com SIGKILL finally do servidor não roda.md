---
title: "Playwright webServer mata com SIGKILL: finally do servidor não roda"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-stellar-beaver-475de3cf1b9e]
candidate_id: "5506776e"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Playwright webServer mata com SIGKILL: finally do servidor não roda

# Contexto
O problema ocorre quando o servidor de smoke é encerrado pelo Playwright, que usa SIGKILL por padrão. Isso causa que o finally do servidor não seja executado, resultando em recursos temporários não limpos.

# Detalhes
Playwright encerra o webServer com SIGKILL, o que mata o processo antes de que o finally do servidor possa ser executado. Para resolver isso, é necessário configurar um handler para SIGTERM que permita uma saída graciosa.

# Próximos passos
1. Instalar o signal.signal(SIGTERM, lambda *_: sys.exit(0)) antes de iniciar o servidor com uvicorn.run.
2. Medir o resultado após a execução do make ui-smoke usando o comando ls para verificar se os recursos temporários foram corretamente limpos.

## Conexões
- [[Design de Interface com Agente]]
