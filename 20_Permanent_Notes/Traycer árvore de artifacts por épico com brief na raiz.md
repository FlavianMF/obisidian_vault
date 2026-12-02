---
title: "Traycer: árvore de artifacts por épico com brief na raiz"
type: pattern
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [pattern, deck-engine]
candidate_id: "0c8f272c"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Traycer: árvore de artifacts por épico com brief na raiz

## Contexto
O problema atual é que agentes filhos criam artifacts sem estrutura, resultando em uma árvore desorganizada e difícil de navegar.

## Detalhes
1. **Epic Brief**: Crie um epic brief (/traycer-epic-brief) como raiz do épico.
2. **Iniciativas Filhas**: Cada iniciativa vira um filho do epic brief, com os seguintes elementos:
   - **Plano**: Descrição detalhada da iniciativa.
   - **Rubrica**: Critérios para avaliar a iniciativa.
   - **Log**: Registro de atividades e progresso.
   - **Tickets**: Um ticket por sprint, via /traycer-ticket-breakdown.

## Próximos passos
1. Criar o epic brief (/traycer-epic-brief).
2. Documentar como criar iniciativas filhas com os elementos necessários.
3. Treinar agentes para seguir a estrutura definida.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
