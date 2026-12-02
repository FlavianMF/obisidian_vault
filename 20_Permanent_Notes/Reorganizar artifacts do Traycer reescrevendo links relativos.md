---
title: "Reorganizar artifacts do Traycer reescrevendo links relativos"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, artifacts]
candidate_id: "a4b3bd36"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Reorganizar artifacts do Traycer reescrevendo links relativos

## Contexto
O projeto "artifacts" requer a reorganização das pastas de artifacts. É necessário mover essas pastas e, ao fazer isso, reescrever os links relativos para que apontem para o novo caminho.

## Detalhes
1. **Movimentação das Pastas**: Aninhar as pastas de artifacts em um novo local.
2. **Script de Reescrita**: Desenvolver um script que:
   - Resolva cada link relativo contra o caminho antigo.
   - Mapeia o link para o novo caminho.
   - Recalcula os links usando `relpath`.
3. **Validação**: Após a reescrita, validar que todos os alvos existem.
4. **Backup**: Realizar backup das pastas antes de realizar as mudanças.

## Próximos Passos
- Desenvolver e testar o script de reescrita.
- Executar o script em um ambiente de teste.
- Validar a reescrita dos links.
- Realizar backup das pastas.
- Aplicar as mudanças em produção.

## Conexões
- [[Design de Interface com Agente]]
