---
title: Flutter Web baixa fontes e CanvasKit do gstatic por padrão
type: trap
tags: [flutter, web, fonts, canvaskit, privacy, lgpd]
created: 2026-11-09
summary: Fontes e CanvasKit baixados automaticamente de gstatic.com, possivelmente expõs IP (LGPD).
confidence: low
provenance: sb-nightly-triage
---

# Flutter Web baixa fontes e CanvasKit do gstatic por padrão

## Contexto
O Flutter Web busca fontes padrão como Roboto e fallback para emojis em `fonts.gstatic.com` e o CanvasKit em `www.gstatic.com`. Isso ocorre sem qualquer consentimento prévio, possivelmente expõs o IP do usuário (LGPD).

## Detalhes
- **Fontes padrão**: Roboto e fallback para emojis.
- **CanvasKit**: Baixado de `www.gstatic.com`.
- **Exposição de IP**: Possível exposição de IP do usuário devido à origem CDN.

## Próximos passos
- Confirmar nomes das fontes e CanvasKit por versão.
- Implementar fontes como assets.
- Configurar `fontFallbackBaseUrl` para cópia própria.
- Usar `--no-web-resources-cdn/useLocalCanvasKit` para CanvasKit local.
- Remover `gstatic.com` do CSP (Content Security Policy) e SW (Service Worker).
