---
title: "Read grande de admin-auditoria-dark.png"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, outlet_promo]
candidate_id: "4b95056d"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Read grande de admin-auditoria-dark.png

## Contexto
O arquivo `admin-auditoria-dark.png` é responsável por retornar uma quantidade significativa de dados, aproximadamente 46 mil caracteres, em uma única requisição. Isso pode levar a problemas de desempenho e segurança, especialmente se o contexto desses dados for grande ou complexo.

## Detalhes
Para evitar problemas de desempenho e manter o contexto pequeno, é recomendável buscar os dados antes de ler o trecho específico. Isso pode ser feito usando parâmetros como `offset` e `limit` para controlar a quantidade de dados retornados em cada requisição.

## Próximos passos
- Implementar a lógica para buscar os dados com `offset` e `limit`.
- Testar a implementação para garantir que o contexto seja mantido e que o desempenho seja otimizado.
- Documentar o processo e as considerações de segurança associadas.

## Conexões
- [[Design de Interface com Agente]]
