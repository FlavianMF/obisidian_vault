---
title: "Traycer: mover pasta de artifact quebra links relativos e caminhos em briefs"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, deck-engine]
candidate_id: "f6afc77f"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Traycer: mover pasta de artifact quebra links relativos e caminhos em briefs

## Contexto
O problema ocorre quando se tenta mover pastas dentro do diretório `artifacts/` do projeto `deck-engine`. A operação ressincroniza o conteúdo, mas causa problemas com links markdown relativos, href em HTML e caminhos rootless epics/<id>/artifacts/... que ficam velhos.

## Detalhes
- **Operação**: Movimentar pastas dentro de `artifacts/`.
- **Efeitos**:
  - Links markdown relativos quebram.
  - Hrefs em HTML ficam desatualizados.
  - Caminhos rootless epics/<id>/artifacts/... ficam velhos.
- **Solução sugerida**: Rode `rg` nos artifacts e no estado externo dos agentes antes e depois da operação. Mova só entre sprints, com os agentes parados, e mande o mapa antigo para novo ao orquestrador.

## Próximos passos
- Verificar se a solução sugerida resolve o problema.
- Documentar o processo de movimentação de pastas em artifacts/ e as etapas necessárias para evitar quebrar links e caminhos.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
