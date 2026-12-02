---
title: "Supabase Auth - SMTP padrão só entrega para a equipe e limita a 2 e-mails por hora"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo]
candidate_id: "8808db40"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Supabase Auth - SMTP padrão só entrega para a equipe e limita a 2 e-mails por hora

## Contexto
O Supabase Auth utiliza o SMTP padrão do provedor de hospedagem para enviar e-mails de autenticação, como links mágicos, OTPs e convites. No entanto, este método tem limitações que podem afetar a funcionalidade da autenticação em ambientes de produção.

## Detalhes
- **Limitação SMTP Padrão**: O Supabase hospedado só envia e-mails de autenticação para membros da organização e limita o envio a 2 e-mails por hora. Se um endereço de e-mail não for autorizado, o erro 'Email address not authorized' será exibido.
- **SMTP Proprio**: Com o uso de um SMTP próprio, o limite padrão de envio de e-mails de autenticação passa a 30 e-mails por hora, ajustável. No entanto, é necessário configurar o SMTP para que o Supabase possa enviar e-mails corretamente.
- **Link Mágico em Produção**: Para que o link mágico funcione corretamente em produção, é necessário ter um SMTP próprio e um domínio configurado com SPF e DKIM.

## Próximos Passos
1. Configurar um SMTP próprio para o Supabase.
2. Verificar a configuração do SPF e DKIM no domínio utilizado.
3. Testar o envio de e-mails de autenticação para garantir que tudo esteja funcionando corretamente.

## Conexões
- [[Design de Interface com Agente]]
