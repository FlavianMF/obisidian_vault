---
title: "Traycer: Opus planeja e revisa, Sonnet implementa"
type: decision
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [decision, traycer-cosmic-wombat-0e033100fc43]
candidate_id: "d160c747"
tier: "L3"
score: 0.9
provenance: sb-nightly-triage
confidence: low
---

# Traycer: Opus planeja e revisa, Sonnet implementa

## Contexto
A decisão envolve a divisão de responsabilidades entre os componentes Opus e Sonnet do projeto Traycer. Opus será responsável por planejar e revisar tarefas, enquanto Sonnet será responsável pela implementação e testes dessas tarefas.

## Detalhes
- **Regra de Projeto**: traycer-ecc.md
- **Guia**: ~/.traycer/agent-selection-guide.md
- **Plano e Revisão**: Opus planeja e revisa as tarefas.
- **Implementação e Testes**: Sonnet implementa e testa as tarefas planejadas por Opus.
- **ECC**: Planeja as tarefas, mas não executa elas.
- **Execução**: O agente Traycer executa apenas os planos criados por Opus em `docs/plans/`.

## Próximos Passos
1. Revisar a regra de projeto traycer-ecc.md.
2. Atualizar o guia ~/.traycer/agent-selection-guide.md para refletir as responsabilidades de Opus e Sonnet.
3. Implementar a lógica de planejamento e revisão em Opus.
4. Implementar a lógica de implementação e testes em Sonnet.
5. Testar o fluxo completo de planejamento, implementação e execução de tarefas.

## Conexões
- [[Design de Interface com Agente]]
