---
title: "Tokenizador HTML caseiro: texto cru não vale dentro de svg/math"
type: concept
created: 2026-11-13
moc: "Design de Interface com Agente"
tags: [html, svg, math, tokenizador, XSS]
source_inbox: "300dfe58-tokenizador-html-caseiro-texto-cru-nao-vale-dentro-de-svg-ma.md"
tier: "L3"
score: 0.827
provenance: sb-nightly-triage
confidence: low
---

# Tokenizador HTML caseiro: texto cru não vale dentro de svg/math

title, style e textarea só são texto cru em HTML. Dentro de <svg> ou <math> o navegador parseia o conteúdo: <img> sai do SVG e carrega, e o <style> de SVG decodifica entidade. Um build que varre rede e pula texto cru deixa vazar requisição. Sonda: <svg><title><img src=https://x></title></svg>.

# Tokenizador HTML caseiro: texto cru não vale dentro de svg/math

## Contexto
O tokenizador HTML caseiro é uma ferramenta que processa e analisa o conteúdo HTML para extrair informações relevantes. No entanto, ao lidar com elementos específicos como `<svg>` e `<math>`, o navegador interpreta o conteúdo de forma diferente.

## Detalhes
Dentro de elementos `<svg>` ou `<math>`, o navegador parseia o conteúdo, o que pode levar a comportamentos inesperados. Por exemplo:
- O elemento `<img>` dentro de `<svg>` sai do contexto SVG e carrega a imagem.
- O elemento `<style>` dentro de `<svg>` decodifica entidades, permitindo a execução de código.

Um build que varre a rede e pula texto cru pode deixar vazar requisições, pois o conteúdo dentro de `<svg>` ou `<math>` não é tratado como texto cru.

## Armadilhas
- **SVG Injection**: O uso de elementos `<img>` dentro de `<svg>` pode levar à injeção de conteúdo externo.
- **MathML Injection**: Similar ao SVG, elementos dentro de `<math>` podem ser usados para injeção de conteúdo.

## Próximos passos
- Revisar a implementação do tokenizador HTML caseiro para garantir que ele não interprete incorretamente o conteúdo dentro de `<svg>` e `<math>`.
- Testar a ferramenta em cenários específicos para verificar se os comportamentos inesperados são corrigidos.
- Documentar as limitações do tokenizador HTML caseiro, especialmente em relação a elementos `<svg>` e `<math>`.

## Conexões
- [[Design de Interface com Agente]]
