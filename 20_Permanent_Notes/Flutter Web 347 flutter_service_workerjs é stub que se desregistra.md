---
title: "Flutter Web 3.47: flutter_service_worker.js é stub que se desregistra"
type: concept
created: 2026-11-24
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [flutter, web, pwa, service-worker]
source_inbox: "0c76c9d8-flutter-web-3-47-flutter-service-worker-js-e-stub-que-se-des.md"
tier: "L3"
score: 0.93
provenance: sb-nightly-triage
confidence: low
---

# Flutter Web 3.47: flutter_service_worker.js é stub que se desregistra

O build gera um SW de limpeza (unregister + recarrega abas) e o bootstrap padrão o registra. PWA precisa de SW próprio e flutter_bootstrap.js customizado sem serviceWorkerSettings; nomes de arquivo não têm hash, então cache longo quebra update (use no-cache + ETag).

# Flutter Web 3.47: flutter_service_worker.js é stub que se desregistra

## Contexto
O build do Flutter Web 3.47 gera um service worker (`flutter_service_worker.js`) que é um stub que se desregistra imediatamente após o carregamento. Isso pode causar problemas em aplicativos PWA (Progressive Web App), pois o service worker padrão não é adequado para suportar a funcionalidade de PWA.

## Detalhes
- **Problema**: O stub service worker desregistra-se, forçando o recarregamento das abas.
- **Solução**: É necessário ter um service worker próprio e personalizar o `flutter_bootstrap.js` para evitar o uso de `serviceWorkerSettings`. Além disso, é importante garantir que os nomes dos arquivos não contenham hash, para evitar que o cache longo cause problemas com updates.

## Próximos passos
1. **Customizar `flutter_bootstrap.js`**: Remover a configuração de `serviceWorkerSettings`.
2. **Implementar service worker próprio**: Criar um service worker personalizado e configurá-lo corretamente.
3. **Testar**: Realizar testes para garantir que o PWA funcione conforme esperado, sem problemas de cache ou recarregamento inesperado.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
