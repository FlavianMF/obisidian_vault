---
title: "google_sign_in 7 carrega o SDK gsi no boot do Flutter Web"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo-ev]
candidate_id: "0b1311f4"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# google_sign_in 7 carrega o SDK gsi no boot do Flutter Web

## Contexto
O registerWith do google_sign_in_web 1.1.3 cria o plugin, e o construtor chama loader.loadWebSdk() no boot. Para não carregar o Google antes do toque, use só as federadas nativas (google_sign_in_android, google_sign_in_ios, google_sign_in_platform_interface) e o redirecionamento OAuth do Supabase no Web.

## Detalhes
- **Plugin**: google_sign_in_web 1.1.3
- **Funcionalidade**: registerWith
- **Problema**: SDK gsi carrega no boot, causando carregamento desnecessário

## Armadilhas
- Carregar o Google SDK antes do toque
- Uso incorreto das federadas nativas

## Próximos passos
- Implementar apenas as federadas nativas (google_sign_in_android, google_sign_in_ios, google_sign_in_platform_interface)
- Utilizar o redirecionamento OAuth do Supabase no Web

## Conexões
- [[Design de Interface com Agente]]
