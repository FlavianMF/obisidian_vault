---
title: "Sentry Flutter 9.x no Web carrega JS do browser.sentry-cdn.com"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [sentry, flutter, web, security, csp]
source_inbox: "431a4a20-sentry-flutter-9-x-no-web-carrega-js-do-browser-sentry-cdn-c.md"
tier: "L3"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Sentry Flutter 9.x no Web carrega JS do browser.sentry-cdn.com

WebSdkIntegration injeta bundle.tracing.min.js de https://browser.sentry-cdn.com (com SRI) quando autoInitializeNativeSdk=true; CSP precisa liberar script-src, e esse JS captura erros sem o beforeSend do Dart.

# Sentry Flutter 9.x no Web carrega JS do browser.sentry-cdn.com

## Contexto
O Sentry Flutter 9.x, quando usado em um projeto web, injeta automaticamente o bundle `tracing.min.js` de `https://browser.sentry-cdn.com`. Este comportamento ocorre quando a opção `autoInitializeNativeSdk` é definida como `true`.

## Detalhes
- **Injeção de Script**: O `bundle.tracing.min.js` é carregado via CDN, com integração de Subresource Integrity (SRI).
- **CSP Requisito**: Para que o script seja carregado corretamente, a política de segurança do conteúdo (CSP) deve permitir a origem `https://browser.sentry-cdn.com` no campo `script-src`.
- **Captura de Erros**: O JavaScript injetado captura erros sem a utilização do `beforeSend` do Dart, o que pode levar a problemas de monitoramento incompletos.

## Próximos Passos
1. **Verificar CSP**: Verificar e ajustar a política de segurança do conteúdo (CSP) para permitir a origem `https://browser.sentry-cdn.com`.
2. **Configurar beforeSend**: Implementar o `beforeSend` no Dart para garantir que erros sejam capturados corretamente.
3. **Testar**: Realizar testes em diferentes ambientes para confirmar que o comportamento é conforme esperado.

## Conexões
- [[Design de Interface com Agente]]
