---
title: "Read grande de p1.png"
type: pattern
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [pattern, traycer-residencia-cariri-projects-fierce-platypus-4b4176ff7fd5]
candidate_id: "3f578096"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Read grande de p1.png

## Contexto
O arquivo `p1.png` retorna aproximadamente 205 mil caracteres de uma só vez, o que pode levar a problemas de desempenho e uso excessivo de memória.

## Detalhes
Para lidar com este problema, é recomendável buscar os dados necessários antes de ler o arquivo completo. Ao fazer isso, é possível especificar um `offset` e um `limit` para controlar o tamanho do trecho que será lido, mantendo assim o contexto pequeno e eficiente.

## Próximos passos
- Implementar a leitura de arquivos grandes utilizando `offset` e `limit`.
- Testar a implementação em diferentes cenários para garantir que o desempenho seja otimizado.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
