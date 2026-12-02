---
title: "Firebase Analytics Web inicializa gtag na primeira chamada, até no disable"
type: concept
created: 2026-11-24
moc: "Tecnologias Web"
tags: [firebase_analytics_web, flutter_web, consentimento_lgpd]
source_inbox: "3663ea5c-firebase-analytics-web-inicializa-gtag-na-primeira-chamada-a.md"
tier: "L3"
score: 0.983
provenance: sb-nightly-triage
confidence: low
---

# Firebase Analytics Web inicializa gtag na primeira chamada, até no disable

No firebase_analytics_web (0.6.x), o _delegate chama initializeAnalytics do JS no primeiro método invocado, inclusive setAnalyticsCollectionEnabled(false). Para gate de consentimento LGPD no Flutter Web, não toque no FirebaseAnalytics (nem Firebase.initializeApp) antes do consentimento; no nativo, use firebase_analytics_collection_enabled=false no AndroidManifest e FIREBASE_ANALYTICS_COLLECTION_ENABLED=false no Info.plist, porque first_open sai antes do Dart.

# Firebase Analytics Web inicializa gtag na primeira chamada, até no disable

## Contexto
No firebase_analytics_web (0.6.x), o _delegate chama initializeAnalytics do JS no primeiro método invocado, inclusive setAnalyticsCollectionEnabled(false). Para gate de consentimento LGPD no Flutter Web, não toque no FirebaseAnalytics (nem Firebase.initializeApp) antes do consentimento; no nativo, use firebase_analytics_collection_enabled=false no AndroidManifest e FIREBASE_ANALYTICS_COLLECTION_ENABLED=false no Info.plist, porque first_open sai antes do Dart.

## Detalhes
- **firebase_analytics_web**: Versão 0.6.x
- **Flutter Web**: Gerencia o consentimento LGPD
- **Consentimento LGPD**: Não toque em FirebaseAnalytics antes do consentimento
- **Nativo Android**: Use `firebase_analytics_collection_enabled=false` no AndroidManifest
- **Nativo iOS**: Use `FIREBASE_ANALYTICS_COLLECTION_ENABLED=false` no Info.plist

## Próximos passos
- Verificar a versão do firebase_analytics_web em uso
- Implementar o gate de consentimento LGPD no Flutter Web
- Configurar as configurações nativas para Android e iOS

## Conexões
- [[Tecnologias Web]]
