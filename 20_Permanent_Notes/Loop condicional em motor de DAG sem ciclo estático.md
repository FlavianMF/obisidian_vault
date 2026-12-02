---
title: "Loop condicional em motor de DAG sem ciclo estático"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, flows-editor]
candidate_id: "35805680"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Loop condicional em motor de DAG sem ciclo estático

## Contexto
O flows-editor é um motor de fluxos que proíbe ciclos em suas DAGs. Para implementar loops condicionais, é necessário uma abordagem específica.

## Detalhes
Para permitir loops condicionais em um motor que proíbe ciclos, siga estas etapas:

1. **Declarar loop_to/max_loops**: No nó onde deseja iniciar o loop, declare as variáveis `loop_to` e `max_loops`.
2. **Disparar no ponto de decisão**: Dispare o loop apenas nos pontos de decisão existentes, como `reject_gate` ou esgotamento de `on_fail.retry`.
3. **Resetar o alvo e rio abaixo**: Quando o loop é disparado, resete o alvo e tudo abaixo dele para o estado `pending`, reusando a função `new_node_state()`.
4. **Evitar estado novo na TRANSITIONS**: Não adicione novos estados nas TRANSITIONS.
5. **Mantenha a validação de ciclo intocada**: Mantenha a validação de ciclo intocada para evitar ciclos indesejados.

## Próximos passos
- Implementar a lógica no código do flows-editor.
- Testar a implementação em diferentes cenários para garantir que os loops condicionais funcionem corretamente.
- Documentar a nova funcionalidade para outros desenvolvedores.

## Conexões
- [[Design de Interface com Agente]]
