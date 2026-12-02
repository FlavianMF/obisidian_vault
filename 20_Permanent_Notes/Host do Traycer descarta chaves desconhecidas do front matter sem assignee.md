---
title: "Host do Traycer descarta chaves desconhecidas do front matter sem assignee"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-mvp3]
candidate_id: "5d7df5c3"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Host do Traycer descarta chaves desconhecidas do front matter sem assignee

## Contexto
O host do Traycer tem um comportamento inconsistente ao lidar com chaves desconhecidas no front matter de arquivos markdown. Quando o campo `assignee` não está presente, as chaves extras como `flow_run` e `flow_node` são descartadas. No entanto, quando `assignee` existe, essas chaves são preservadas.

## Detalhes
- **Projeto**: traycer-mvp3
- **Origem**: agent
- **Testado por**: spike
- **Artefato**: descartável

## Armadilhas
- O comportamento inconsistente pode levar a perda de informações importantes se o campo `assignee` não for cuidadosamente gerenciado.
- Pode haver problemas de integridade dos dados se as chaves desconhecidas forem descartadas sem motivo.

## Próximos passos
- Verificar se há outras chaves desconhecidas que podem ser afetadas por este comportamento.
- Implementar uma regra de negócios para garantir que o campo `assignee` sempre seja preenchido, mesmo que vazio.
- Realizar testes adicionais para validar o comportamento corrigido.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
