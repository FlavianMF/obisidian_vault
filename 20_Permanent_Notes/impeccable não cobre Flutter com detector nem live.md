---
title: "impeccable não cobre Flutter com detector nem live"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [flutter, impeccable, web, dom, canvas]
source_inbox: "0b17fc01-impeccable-nao-cobre-flutter-com-detector-nem-live.md"
tier: "L2"
score: 0.813
provenance: sb-nightly-triage
confidence: low
---

# impeccable não cobre Flutter com detector nem live

Hook/detector da impeccable só lê tsx/jsx/html/vue/svelte/astro/css/ts/js, não .dart; live e generate dependem de DOM e o Flutter Web desenha em canvas.

# impeccable não cobre Flutter com detector nem live

## Contexto
A impeccable é uma ferramenta que detecta e corrige problemas de acessibilidade em aplicativos web. No entanto, ela não suporta diretamente o Flutter, que é um framework para construir aplicativos multiplataforma.

## Detalhes
- **Hook/Detector**: A impeccable só lê arquivos com extensões como `.tsx`, `.jsx`, `.html`, `.vue`, `.svelte`, `.astro`, `.css`, `.ts`, `.js`. Arquivos com a extensão `.dart` não são suportados.
- **Live e Generate**: Essas funcionalidades dependem de um DOM (Document Object Model), que é uma representação em memória do HTML. No Flutter Web, o desenho é feito em um canvas, o que significa que essas funcionalidades não funcionarão corretamente.

## Próximos passos
- **Platform Adaptive**: Verificar a seção "Platform adaptive" no `PRODUCT.md` para entender como a impeccable pode ser adaptada para suportar Flutter.
- **Audit Nativo**: Realizar um audit nativo do aplicativo Flutter para identificar problemas de acessibilidade.
- **Critique por Screenshot**: Usar capturas de tela para realizar uma critique visual dos componentes do aplicativo.
- **Tokens no YAML do DESIGN.md**: Gerar código Dart a partir de tokens definidos no `DESIGN.md` usando ferramentas como o Goldens.
- **Contraste e Goldens**: Verificar o contraste entre os elementos do aplicativo e garantir que os testes de Golden estejam configurados corretamente.

## Conexões
- [[Design de Interface com Agente]]
