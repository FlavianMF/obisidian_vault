---
title: "Orquestrar agentes Traycer em sequência com spec de épico como handoff"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, feat-traycer-context-sharing]
candidate_id: "05f2bc9b"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Orquestrar agentes Traycer em sequência com spec de épico como handoff

## Contexto
O objetivo é criar um processo eficiente para orquestrar múltiplos agentes Traycer, onde cada agente trabalha em uma camada específica do projeto. O processo deve garantir que cada agente leia apenas o necessário, trabalhe em um worktree compartilhado e delegue testes a outros agentes.

## Detalhes
1. **Gravação do artifact spec**: Um artefato de especificação (spec) é gravado no épico, contendo fatos verificados, restrições e critérios de aceitação por camada.
2. **Trabalho dos agentes filhos**: Cada agente filho lê apenas o spec relevante para sua camada de trabalho.
3. **Worktree compartilhado**: Todos os agentes trabalham em um worktree compartilhado, permitindo que as alterações sejam coordenadas entre eles.
4. **Commit das camadas**: Cada agente filho commita suas alterações em uma camada específica.
5. **Delegação de testes**: O agente medium é responsável por delegar os testes aos agentes filhos.
6. **Confirmação e arquivamento**: O orquestrador confere os commits dos agentes filhos e arquiva-os após a conclusão da camada.

## Próximos passos
- Implementar a gravação do artifact spec no épico.
- Desenvolver a lógica para que cada agente filho leia apenas o spec relevante.
- Configurar o worktree compartilhado para todos os agentes.
- Implementar a funcionalidade de commit das camadas pelos agentes filhos.
- Desenvolver a delegação de testes pelo agente medium.
- Implementar a confirmação e arquivamento dos commits pelos agentes filhos.

## Conexões
- [[Design de Interface com Agente]]
