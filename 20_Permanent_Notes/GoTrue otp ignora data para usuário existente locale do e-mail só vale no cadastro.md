---
title: "GoTrue: /otp ignora data para usuário existente; locale do e-mail só vale no cadastro"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, feat-prd2-2-auth]
candidate_id: "71497b35"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# GoTrue: /otp ignora data para usuário existente; locale do e-mail só vale no cadastro

# Contexto

O problema ocorre ao usar o endpoint `signInWithOtp` do GoTrue para autenticar usuários existentes. Quando a data é fornecida, ela é armazenada apenas no campo `user_metadata`, mas não é usada para outras operações.

# Detalhes

- **Problema**: A data fornecida ao `signInWithOtp` só é armazenada em `user_metadata` e não é utilizada para determinar o locale do e-mail ou para outras operações.
- **Solução**: Após o login, é necessário atualizar os metadados do usuário usando a API `PUT /auth/v1/user` (updateUser) para refletir a troca de idioma. Além disso, o assunto do e-mail também pode ser atualizado usando templates Go.

# Próximos passos

1. Implementar a atualização dos metadados do usuário após o login.
2. Testar a implementação para garantir que a data e o locale sejam corretamente refletidos.
3. Atualizar o template de e-mail para aceitar templates Go.
4. Documentar as mudanças para a equipe de desenvolvimento.

## Conexões
- [[Design de Interface com Agente]]
