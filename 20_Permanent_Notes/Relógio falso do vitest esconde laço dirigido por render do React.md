---
title: "Relógio falso do vitest esconde laço dirigido por render do React"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-mvp4-5]
candidate_id: "2558ddb9"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Relógio falso do vitest esconde laço dirigido por render do React

## Contexto
O uso de `vi.useFakeTimers` em testes com vitest pode ocultar comportamentos reais de renderização, efeitos e chamadas assíncronas no React. Isso pode levar a testes que passam em ambientes falso-timer mas falham em produção.

## Detalhes
- **Problema**: Quando se usa `vi.useFakeTimers` com `shouldAdvanceTime`, o laço real de render, efeito e fetch são executados apenas 2 vezes em um intervalo de 2100 ms.
- **Comportamento esperado**: Em tempo real, o mesmo laço deve fazer 387 pedidos em 500 ms.
- **Conclusão**: Para medir a cadência de polling no App, é necessário usar o tempo real (pausa curta menor que o intervalo) e confirmar por mutação que o teste falha sem a correção.

## Próximos passos
- Verificar se o laço de render, efeito e fetch estão sendo executados corretamente em tempo real.
- Implementar uma verificação de mutação para garantir que o teste falhe sem a correção.
- Considerar a utilização de `vi.useRealTimers` para testes que dependem de comportamentos reais de timers.

## Conexões
- [[Design de Interface com Agente]]
