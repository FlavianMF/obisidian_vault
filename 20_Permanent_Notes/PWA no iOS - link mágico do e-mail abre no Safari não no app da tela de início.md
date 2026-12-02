---
title: "PWA no iOS - link mágico do e-mail abre no Safari, não no app da tela de início"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo]
candidate_id: "824da630"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# PWA no iOS - link mágico do e-mail abre no Safari, não no app da tela de início

## Contexto
No iOS, o PWA instalado roda com armazenamento isolado. Quando um link mágico (geralmente enviado por e-mail) é clicado, ele abre no navegador padrão (Safari), resultando em uma sessão separada do app instalado.

## Detalhes
O problema ocorre porque o PWA e o Safari têm armazenamentos isolados, portanto, a interação com o link mágico não transmite a sessão do PWA para o app. A solução consiste em incluir um código OTP no e-mail, que o usuário deve digitar dentro do PWA para autenticar.

## Próximos passos
1. Implementar a função de envio de OTP no backend usando Supabase.
2. Modificar o template do e-mail para incluir o OTP.
3. Adicionar a funcionalidade de entrada de OTP no PWA.
4. Testar a integração para garantir que o OTP seja corretamente verificado e a sessão seja mantida no app.

## Conexões
- [[Design de Interface com Agente]]
