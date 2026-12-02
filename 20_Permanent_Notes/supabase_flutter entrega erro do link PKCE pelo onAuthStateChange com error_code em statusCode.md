---
title: "supabase_flutter entrega erro do link PKCE pelo onAuthStateChange, com error_code em statusCode"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, feat-prd2-2-auth]
candidate_id: "e661405e"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# supabase_flutter entrega erro do link PKCE pelo onAuthStateChange, com error_code em statusCode

## Contexto
No supabase_flutter 2.18 (gotrue 2.27), o erro do link de retorno (?error_code=otp_expired) e o verificador PKCE ausente (link aberto em outra origem) não são corretamente tratados no app. Eles chegam como erro no stream onAuthStateChange, via notifyException. O error_code da URL está em AuthException.statusCode, não em code.

## Detalhes
- **Versão**: supabase_flutter 2.18 (gotrue 2.27)
- **Erro**: Erro do link de retorno e verificador PKCE ausente
- **Sessão**: ecea924e-64bf-4e21-9f5a-4c0a7d9234fb

## Próximos passos
- O app precisa ouvir onError do stream para mostrar o erro traduzido na entrada.

## Conexões
- [[Design de Interface com Agente]]
