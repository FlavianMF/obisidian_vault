---
title: "Base de app como template repo + make init com tokens"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, flv]
candidate_id: "12129070"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Base de app como template repo + make init com tokens

## Contexto
O projeto FLV requer uma estrutura de base para aplicativos que possa ser facilmente derivada e personalizada. A ideia é usar um repositório-template como base, que contém um identificador de placeholder (como "App Base", "app_base", etc.) e um script `tool/init_project.sh` que substitui esses tokens do mais específico ao geral.

## Detalhes
- **Repo-base**: O repositório-template contém um identificador de placeholder que será substituído pelo script.
- **Script `init_project.sh`**: Este script é responsável por trocar os tokens do mais específico ao geral, mover pacotes Kotlin e remover blocos entre marcadores `base:start` e `base:end`.
- **CI/CD**: O pipeline CI tem um job que executa o script `init_project.sh` e compila o app derivado.

## Próximos passos
- Implementar o script `init_project.sh` conforme descrito.
- Configurar o job de CI para rodar o script e compilar o app derivado.
- Testar a estrutura de base com diferentes identificadores de placeholder.

## Conexões
- [[Design de Interface com Agente]]
