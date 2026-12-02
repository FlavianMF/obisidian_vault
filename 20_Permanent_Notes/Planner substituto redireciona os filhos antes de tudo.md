---
title: "Planner substituto redireciona os filhos antes de tudo"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, autobuild-vault]
candidate_id: "f614e7aa"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Planner substituto redireciona os filhos antes de tudo

## Contexto
Quando um Planner de autobuild cai e outro assume, ocorrem problemas com a comunicação entre os filhos e o novo Planner. Os filhos continuam a reportar ao id do Planner quebrado, causando reativação do agente quebrado.

## Detalhes
O novo Planner deve enviar seu próprio id ao par na primeira ação, em vez de responder pelo responseId do thread antigo. Isso garante que os filhos sejam corretamente redirecionados para o novo Planner.

## Próximos passos
1. Implementar a mudança no código do Planner para que ele envie seu próprio id na primeira ação.
2. Realizar testes para verificar se os filhos agora estão sendo corretamente redirecionados.
3. Atualizar a documentação sobre o comportamento do Planner em caso de falha.

## Conexões
- [[Design de Interface com Agente]]
