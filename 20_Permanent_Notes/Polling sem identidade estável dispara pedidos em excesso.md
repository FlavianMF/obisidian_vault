---
title: "Polling sem identidade estável dispara pedidos em excesso"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-mvp4-5]
candidate_id: "beb6ab4b"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Polling sem identidade estável dispara pedidos em excesso

## Contexto
O hook de polling estava configurado para atualizar os dados e disparar novos pedidos a cada renderização. O problema ocorria porque a identidade do componente não era estável, causando que o efeito reiniciasse constantemente.

## Detalhes
- **Hook**: O hook em questão é responsável por realizar requisições periódicas.
- **Problema**: Sem o uso de `useCallback`, cada renderização alterava a identidade do componente, forçando o efeito a reiniciar.
- **Consequência**: Resultou em uma alta frequência de pedidos, com 387 pedidos em apenas 500 ms.
- **Teste**: O uso de um relógio falso no vitest escondeu o problema, sugerindo que a medição precisa foi necessária para diagnosticar.

## Próximos passos
- Implementar `useCallback` para garantir que a função de polling não seja recriada em cada renderização.
- Medir a cadência dos pedidos em tempo real para validar a correção do problema.

## Conexões
- [[Design de Interface com Agente]]
