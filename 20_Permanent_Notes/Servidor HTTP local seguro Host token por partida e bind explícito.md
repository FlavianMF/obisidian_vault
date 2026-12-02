---
title: "Servidor HTTP local seguro: Host, token por partida e bind explícito"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, feat-agent-flows-t5-servidor]
candidate_id: "19681b2b"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Servidor HTTP local seguro: Host, token por partida e bind explícito

## Contexto
O objetivo é criar um servidor HTTP local seguro que valide o host e exija um token HMAC para métodos não seguros.

## Detalhes
1. **Validação do Host**: O middleware deve validar o host contra os valores permitidos (`127.0.0.1:porta`, `localhost:porta`). Se o host não for válido, deve retornar um status 400.
2. **Token HMAC**: Para métodos não seguros, o middleware deve exigir um cabeçalho `X-Flow-Token` que seja validado usando `hmac.compare_digest`. Se o token não for válido, deve retornar um status 403.
3. **uvicorn.run**: O servidor deve ser iniciado com `uvicorn.run` e o host deve ser definido como constante (`127.0.0.1`) sem opções CLI.

## Próximos passos
1. Implementar a validação do host no middleware.
2. Adicionar a verificação do token HMAC para métodos não seguros.
3. Configurar `uvicorn.run` com o host constante.
4. Realizar testes de mutação para validar as verificações de segurança.
5. Implementar CSP com nonce por resposta para a página inline.

## Conexões
- [[Design de Interface com Agente]]
