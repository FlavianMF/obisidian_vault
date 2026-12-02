---
title: "agy_acp_server esconde modelos Claude sem clientInfo no initialize"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-clever-badger-8f039df7bb39]
candidate_id: "4d5992d1"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# agy_acp_server esconde modelos Claude sem clientInfo no initialize

# Contexto
O servidor ACP do Antigravity tem uma implementação específica que limita a disponibilidade de modelos para diferentes clientes. Especificamente, o servidor só oferece modelos não-Gemini a clientes JetBrains, Zed ou Xcode. O Traycer, por outro lado, não envia clientInfo, resultando em uma lista limitada de modelos disponíveis.

# Detalhes
O problema ocorre porque o servidor ACP verifica o `clientInfo` enviado pelo cliente para determinar quais modelos são visíveis. Se o `clientInfo` não for reconhecido como um dos clientes autorizados, o servidor esconde os modelos não-Gemini. O Traycer, ao não enviar `clientInfo`, não consegue ver esses modelos.

# Próximos passos
Para resolver este problema, é recomendado implementar um proxy stdio que injete o `clientInfo` necessário no pedido do Traycer. Isso evita a necessidade de modificar o código-fonte do host-main.cjs, que é assinado e sobrescrito a cada atualização.

## Conexões
- [[Design de Interface com Agente]]
