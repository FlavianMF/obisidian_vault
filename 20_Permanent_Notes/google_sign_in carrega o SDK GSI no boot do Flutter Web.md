---
title: "google_sign_in carrega o SDK GSI no boot do Flutter Web"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, feat-prd2-2-auth]
candidate_id: "4e0db1b1"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# google_sign_in carrega o SDK GSI no boot do Flutter Web

## Contexto
O problema ocorre com a versão 1.1.3 do pacote `google_sign_in_web` em aplicações Flutter Web. Quando `registerWith` é chamado, o plugin carrega o SDK GSI (Google Sign-In JavaScript API), o que resulta em uma solicitação desnecessária de `accounts.google.com/gsi/client` no boot da aplicação.

## Detalhes
- **Versão**: google_sign_in_web 1.1.3
- **Efeito**: O bundle Web fica sem o SDK GSI, adicionando 182 bytes ao tamanho do bundle.
- **Causa**: A chamada a `loadWebSdk()` no construtor do plugin.

## Próximos passos
- Verificar se há uma atualização do pacote que corrige este problema.
- Considerar a implementação de um workaround para evitar o carregamento desnecessário do SDK GSI.

## Conexões
- [[Design de Interface com Agente]]
