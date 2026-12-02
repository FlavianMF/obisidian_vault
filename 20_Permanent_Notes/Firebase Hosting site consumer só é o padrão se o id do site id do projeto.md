---
title: "Firebase Hosting: site consumer só é o padrão se o id do site = id do projeto"
type: concept
created: 2026-11-24
moc: "Finanças Pessoais"
tags: [firebase, hosting, consumer, project-id]
source_inbox: "1e772c8f-firebase-hosting-site-consumer-so-e-o-padrao-se-o-id-do-site.md"
tier: "L2"
score: 0.95
provenance: sb-nightly-triage
confidence: low
---

# Firebase Hosting: site consumer só é o padrão se o id do site = id do projeto

hosting:sites:create necessário para o consumer quando .firebaserc usa site diferente do project id (ex.: projeto outlet-promo-app, site outlet-promo). Plano dizia 'consumer é o padrão' e valia só em staging. Site id é global; pode estar ocupado.

# Firebase Hosting: site consumer só é o padrão se o id do site = id do projeto

## Contexto
O problema ocorre quando o ID do site especificado no arquivo `.firebaserc` é diferente do ID do projeto. O plano anterior indicava que o "consumer" era o padrão, mas isso valia apenas em ambiente de staging.

## Detalhes
- **Projeto**: `outlet_promo-prd06`
- **Ação necessária**: `hosting:sites:create` é necessário para configurar o consumer quando o ID do site no `.firebaserc` é diferente do ID do projeto.
- **Observação**: O ID do site é global e pode estar ocupado, o que pode levar a problemas de disponibilidade.

## Próximos passos
- Verificar se o ID do site no `.firebaserc` está correto.
- Executar `firebase hosting:sites:create` se necessário.
- Testar a configuração em diferentes ambientes para garantir que tudo funcione conforme esperado.

## Conexões
- [[Finanças Pessoais]]
