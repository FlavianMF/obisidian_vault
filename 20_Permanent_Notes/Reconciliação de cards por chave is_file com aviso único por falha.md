---
title: "Reconciliação de cards por chave + is_file, com aviso único por falha"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, traycer-mvp3]
candidate_id: "3af45403"
tier: "L3"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Reconciliação de cards por chave + is_file, com aviso único por falha

## Contexto
O padrão descreve uma abordagem para reconciliar o estado de cards em um sistema, utilizando arquivos para espelhar o estado. O objetivo é evitar I/O desnecessário durante o polling, mas também lidar com casos em que o card é apagado ou o alvo é trocado.

## Detalhes
- **Espelhamento de Estado**: Utiliza a chave `estado#len(history)` para marcar o estado do card. Isso evita I/O no polling.
- **Problema**: Quando o card é apagado ou o alvo é trocado, o estado não retorna.
- **Fix**: Implementa `is_file()` para verificar se o card está limpo (um stat por step).
- **Log de Erros**: Em caso de falha repetida de escrita em laço de polling:
  - Primeira falha: `log.warning` na primeira vez por run/card.
  - Falhas subsequentes: `log.debug`.
- **Restrições**: O escritor deve recusar symlinks em `index.md` e nas pastas pai.

## Próximos Passos
- Implementar a verificação de `is_file()` para cada step.
- Adicionar lógica para lidar com symlinks em `index.md` e nas pastas pai.
- Testar a implementação em diferentes cenários para garantir que o estado seja corretamente espelhado e que os erros sejam registrados adequadamente.

## Conexões
- [[Design de Interface com Agente]]
