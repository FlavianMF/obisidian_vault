---
title: "Read grande de s2.png"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, webnar-iot-genai]
candidate_id: "00271d23"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Read grande de s2.png

## Contexto
O arquivo `s2.png` devolveu uma quantidade significativa de caracteres, aproximadamente 410 mil, em uma única solicitação. Isso pode levar a problemas de desempenho e uso excessivo de recursos.

## Detalhes
Para evitar esses problemas, é recomendado buscar os dados necessários antes de ler o arquivo completo. Ao fazer isso, é possível especificar um intervalo (offset/limit) para limitar o número de caracteres lidos por solicitação. Isso mantém o contexto pequeno e eficiente.

## Próximos passos
- Implementar a leitura de `s2.png` com suporte a offset e limit.
- Testar a implementação para garantir que o desempenho seja otimizado.
- Documentar o processo e as considerações de desempenho.

## Conexões
- [[Design de Interface com Agente]]
