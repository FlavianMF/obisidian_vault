---
title: "Subagente fino que aponta para prompt no repo"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, traycer-residencia-cariri-projects-fierce-platypus-4b4176ff7fd5]
candidate_id: "185cbcb5"
tier: "L1"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Subagente fino que aponta para prompt no repo

## Contexto
O projeto "traycer-residencia-cariri-projects-fierce-platypus-4b4176ff7fd5" requer um mecanismo para gerenciar prompts de forma consistente e evitar divergências entre o prompt original e a implementação do agente.

## Detalhes
O agente Claude Code atualmente lista quais arquivos ler (prompt-base + camada da empresa) em vez de copiar o texto. Isso garante que o agente sempre esteja alinhado com o prompt original, minimizando a possibilidade de divergências.

## Próximos passos
- Implementar a funcionalidade descrita no projeto.
- Realizar testes para garantir que o agente continue a funcionar conforme esperado.
- Documentar o processo e as mudanças implementadas.

## Conexões
- [[Design de Interface com Agente]]
