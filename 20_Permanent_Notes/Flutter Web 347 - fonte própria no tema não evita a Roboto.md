---
title: "Flutter Web 3.47 - fonte própria no tema não evita a Roboto"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [flutter, web, fonts, roboto]
source_inbox: "410f09b4-flutter-web-3-47-fonte-propria-no-tema-nao-evita-a-roboto.md"
tier: "L3"
score: 0.97
provenance: sb-nightly-triage
confidence: low
---

# Flutter Web 3.47 - fonte própria no tema não evita a Roboto

O engine baixa Roboto se o FontManifest não tiver família 'Roboto' (fontFamily do ThemeData não conta). Com CDN vem de fonts.gstatic.com; com --no-web-resources-cdn o flutter_tools copia Roboto-Regular.ttf (172 KB) para assets/fonts/fallback. Família 'Roboto' no pubspec do app (não de pacote) evita os dois. fontFallbackBaseUrl continua apontando para gstatic mesmo com --no-web-resources-cdn: passar no flutter_bootstrap.js. Lista de fallback: 724 woff2, 21,7 MB.

# Flutter Web 3.47 - fonte própria no tema não evita a Roboto

## Contexto
O problema ocorre em versões do Flutter Web 3.47 onde, mesmo com uma fonte própria definida no `ThemeData`, o engine ainda baixa a fonte Roboto do CDN de `fonts.gstatic.com`.

## Detalhes
- **Problema**: O Flutter Tools baixa Roboto-Regular.ttf (172 KB) para `assets/fonts/fallback` quando o `FontManifest` não especifica a família 'Roboto'.
- **Consequência**: A fonte Roboto é baixada, ocupando espaço e potencialmente resultando em uma carga inicial mais lenta.
- **Solução**: Definir a família 'Roboto' no `pubspec.yaml` do projeto evita que o Flutter Tools baixe a fonte Roboto. No entanto, `fontFallbackBaseUrl` continua apontando para `gstatic`, o que pode levar a problemas com o carregamento de fontes fallback.

## Próximos passos
- Verificar se a definição da família 'Roboto' no `pubspec.yaml` resolve o problema.
- Investigar como configurar corretamente `fontFallbackBaseUrl` para evitar dependências externas.

## Conexões
- [[Design de Interface com Agente]]
