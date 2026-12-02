---
title: "Sondar a lista de redirecionamento do GoTrue pelo flow_state do PKCE"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, outlet_promo-ev]
candidate_id: "622b22e0"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Sondar a lista de redirecionamento do GoTrue pelo flow_state do PKCE

## Contexto
No processo de autorização com code_challenge, é necessário validar o state para garantir a segurança da sessão. O UUID de auth.flow_state é usado como o valor do state. A coluna referrer armazena o redirect_to já validado.

## Detalhes
Para sondar a lista de redirecionamento do GoTrue, pode-se usar um comando curl sem seguir o 302 para verificar se o redirect_to está presente na coluna referrer. Isso permite validar a lista sem gastar e-mail nem limite de OTP.

## Próximos passos
- Realizar o teste usando o comando curl descrito.
- Verificar se o redirect_to está presente na coluna referrer.
- Documentar os resultados do teste.

## Conexões
- [[Design de Interface com Agente]]
