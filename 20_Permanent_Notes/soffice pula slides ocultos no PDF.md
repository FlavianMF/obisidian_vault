---
title: "soffice pula slides ocultos no PDF"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-residencia-cariri-projects-fierce-platypus-4b4176ff7fd5]
candidate_id: "18f82684"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# soffice pula slides ocultos no PDF

## Contexto
O problema ocorre ao converter arquivos `.pptx` em `.pdf` usando o comando `soffice`. Quando um slide tem o atributo `show="0"`, o soffice o omite durante a conversão para PDF.

## Detalhes
- **Problema**: Slides com `show="0"` não são renderizados no PDF gerado.
- **Solução**: Copiar o arquivo `.pptx` e remover o atributo `show="0"` dos arquivos XML correspondentes (`ppt/slides/slide*.xml`) antes de realizar a conversão.

## Próximos passos
1. Identificar os slides ocultos no arquivo `.pptx`.
2. Copiar o arquivo `.pptx` para um local seguro.
3. Remover o atributo `show="0"` dos arquivos XML correspondentes.
4. Realizar a conversão do arquivo modificado para PDF usando `soffice`.

## Conexões
- [[Design de Interface com Agente]]
