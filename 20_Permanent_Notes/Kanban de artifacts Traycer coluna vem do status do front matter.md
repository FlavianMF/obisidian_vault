---
title: "Kanban de artifacts Traycer: coluna vem do status do front matter"
type: decision
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [decision, epics]
candidate_id: "85f7f74d"
tier: "L3"
score: 0.9
provenance: sb-nightly-triage
confidence: low
---

# Kanban de artifacts Traycer: coluna vem do status do front matter

## Contexto
O objetivo é implementar um sistema Kanban para artifacts Traycer, onde a coluna do cartão é determinada pelo status definido no front matter do arquivo.

## Detalhes
- **Cards**: Representam artifacts story/ticket.
- **Coluna**: Determinada pelo valor do campo `status` no front matter, que pode ter os valores 0, 1 ou 2.
- **Arrastar e Editar**: Ao arrastar um cartão para uma nova coluna, apenas a linha `status` é editada de forma atômica.
- **Motor de Criação**: O sistema cria story/ticket automaticamente em cada execução do motor, sem interação manual do agente.
- **Arquivos Lateral e Banco**: Não há necessidade de arquivos laterais ou banco de dados.

## Próximos Passos
1. Implementar a lógica para ler o campo `status` no front matter.
2. Desenvolver a funcionalidade de arrastar e editar apenas a linha `status`.
3. Criar o motor que gera story/ticket automaticamente em cada execução.
4. Testar o sistema em um ambiente de desenvolvimento.
5. Documentar o processo e realizar a implementação em produção.

## Conexões
- [[Design de Interface com Agente]]
