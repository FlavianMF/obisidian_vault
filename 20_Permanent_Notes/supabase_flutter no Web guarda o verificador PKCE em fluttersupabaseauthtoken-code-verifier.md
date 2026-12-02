---
title: "supabase_flutter no Web guarda o verificador PKCE em flutter.supabase.auth.token-code-verifier"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo-ev]
candidate_id: "76b76556"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# supabase_flutter no Web guarda o verificador PKCE em flutter.supabase.auth.token-code-verifier

# Supabase Flutter no Web guarda o verificador PKCE em flutter.supabase.auth.token-code-verifier

## Contexto
O Supabase Flutter SDK é usado para interagir com o Supabase backend em aplicações Flutter. No entanto, há uma armadilha específica ao usar o SDK no ambiente Web.

## Detalhes
Quando se autentica usando o Supabase Flutter no Web, o verificador PKCE (Proof Key for Code Exchange) é armazenado no `localStorage` com a chave `flutter.supabase.auth.token-code-verifier`. Esta chave é usada para garantir a segurança do processo de autenticação.

## Armadilhas
- **Chave Incorreta**: A chave correta para o verificador PKCE no `localStorage` é `flutter.supabase.auth.token-code-verifier`, não `sb-<ref>-auth-token-code-verifier`.
- **Simulação de Outro Navegador**: Para simular uma autenticação em outro navegador, é necessário apagar a chave `flutter.supabase.auth.token-code-verifier` do `localStorage`.

## Próximos Passos
1. Verifique se o verificador PKCE está sendo armazenado corretamente no `localStorage`.
2. Se necessário, apague a chave `flutter.supabase.auth.token-code-verifier` para simular uma autenticação em outro navegador.
3. Certifique-se de que o `HashUrlStrategy` está sendo usado corretamente para evitar problemas com URLs que omitem o `#/`.

## Conexões
- [[Design de Interface com Agente]]
