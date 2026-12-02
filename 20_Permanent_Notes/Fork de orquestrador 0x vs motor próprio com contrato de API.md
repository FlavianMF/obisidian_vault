---
title: "Fork de orquestrador 0.x vs motor próprio com contrato de API"
type: decision
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [decision, epics]
candidate_id: "68bcb3e6"
tier: "L3"
score: 0.9
provenance: sb-nightly-triage
confidence: low
---

# Fork de orquestrador 0.x vs motor próprio com contrato de API

## Contexto
Para a UI de fluxos de agentes, temos duas opções principais: manter o motor Python atual ou criar um fork do orquestrador 0.x. A decisão envolve considerar as funcionalidades desejadas (como DAG xyflow, worktree e wait) e como desacoplar a UI por meio de um contrato de API documentado.

## Detalhes
- **Manter motor Python**: Utilizar o motor Python atual, adaptando-o conforme necessário para atender às necessidades da UI.
- **Fork do orquestrador 0.x**: Criar um fork do orquestrador 0.x, copiando as funcionalidades desejadas e desacoplando a UI por meio de um contrato de API documentado.

## Próximos passos
- Avaliar a viabilidade técnica de cada opção.
- Documentar o contrato de API para a desacoplação da UI.
- Implementar a desacoplação da UI conforme o contrato de API.
- Considerar a adição de Rust como uma alternativa futura, mas adiada até que seja um gatilho de distribuição.

## Conexões
- [[Design de Interface com Agente]]
