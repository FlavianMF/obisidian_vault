---
title: "Read grande de index.html"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, metodo]
candidate_id: "30d1992a"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Read grande de index.html

## Contexto
O projeto "metodo" requer a leitura de arquivos HTML grandes, como `index.html`, que podem conter milhões de caracteres. A leitura direta desses arquivos pode resultar em problemas de desempenho e uso excessivo de memória.

## Detalhes
Ao ler `index.html`, o servidor devolveu aproximadamente 52 mil caracteres de uma vez. Para manter o contexto pequeno e otimizar o desempenho, é recomendável buscar e ler apenas o trecho necessário do arquivo, utilizando parâmetros de offset e limit.

## Próximos passos
- Implementar a leitura de `index.html` com suporte a offset e limit.
- Testar a implementação em diferentes ambientes para garantir desempenho adequado.
- Documentar o processo e as considerações técnicas.

## Conexões
- [[Design de Interface com Agente]]
