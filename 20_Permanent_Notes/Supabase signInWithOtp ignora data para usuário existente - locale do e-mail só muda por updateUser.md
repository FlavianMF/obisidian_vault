---
title: "Supabase signInWithOtp ignora data para usuário existente - locale do e-mail só muda por updateUser"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo-ev]
candidate_id: "63a94708"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Supabase signInWithOtp ignora data para usuário existente - locale do e-mail só muda por updateUser

## Contexto
No GoTrue local (CLI 2.119.0), o processo de autenticação via OTP (signInWithOtp) apresenta um comportamento inesperado. Quando um usuário já existe, o campo `data` no endpoint `/otp` é ignorado. O locale do e-mail enviado durante a autenticação permanece como o padrão, mesmo que um novo locale seja especificado.

## Detalhes
- **Projeto**: outlet_promo-ev
- **Fonte**: agent
- **Ocorrências**: 1
- **Sessões**: 1
- **ID da Sessão**: b8eac82b-616d-4656-a952-f57500272baf

## Armadilhas
- O locale do e-mail enviado durante a autenticação via OTP não é atualizado automaticamente.
- Para alterar o locale do e-mail, é necessário realizar uma chamada adicional ao endpoint `PUT /auth/v1/user` com o campo `data.locale`.

## Próximos passos
- Verificar se há uma correção ou patch disponível para o GoTrue local.
- Implementar uma solução alternativa no app para garantir que o locale do e-mail seja atualizado corretamente durante a autenticação via OTP.

## Conexões
- [[Design de Interface com Agente]]
