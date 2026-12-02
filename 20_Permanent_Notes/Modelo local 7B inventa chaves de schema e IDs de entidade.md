---
title: "Modelo local 7B inventa chaves de schema e IDs de entidade"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-dotfiles-control-pc]
candidate_id: "420c4a6e"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Modelo local 7B inventa chaves de schema e IDs de entidade

## Contexto
O modelo Qwen 2.5 Coder 7B gerou um código ESPHome com erros na definição de chaves de schema e IDs de entidade. O código incorreto usou `mac_address` em vez de `target_mac_address`, criou uma entidade Home Assistant (HA) inesperada, e usou o comando `notify` errado.

## Detalhes
- **Erro**: Qwen gerou um código ESPHome com `mac_address` em vez de `target_mac_address`.
- **Entidade HA Inesperada**: Qwen criou uma entidade HA inesperada.
- **Comando Notify Errado**: Qwen usou o comando `notify` errado.

## Armadilhas
- **Chaves de Schema Incorretas**: O uso incorreto de `mac_address` em vez de `target_mac_address`.
- **Entidade HA Inesperada**: A criação de uma entidade HA sem justificativa.
- **Comando Notify Errado**: O uso de um comando `notify` inapropriado.

## Próximos Passos
1. Cole as chaves exatas e listas de entidades no prompt.
2. Exija `TODO_<NOME>` para dados ausentes.
3. Valide o código por máquina usando `esphome config` e `git apply --check`.

## Conexões
- [[Design de Interface com Agente]]
