---
title: "Playwright page.clock.install deixa o tempo correr"
type: concept
created: 2026-11-13
moc: "Design de Interface com Agente"
tags: [playwright, clock, timer]
source_inbox: "9f0c7185-playwright-page-clock-install-deixa-o-tempo-correr.md"
tier: "L2"
score: 0.947
provenance: sb-nightly-triage
confidence: low
---

# Playwright page.clock.install deixa o tempo correr

Sem pauseAt, o relógio falso anda com o tempo real e o timer erra por 1 s. Use install({time:0}) e depois pauseAt(1000) antes de abrir a página, e avance com runFor.

# Playwright page.clock.install deixa o tempo correr

## Contexto
O uso do método `page.clock.install` em Playwright pode levar a problemas se não for configurado corretamente. Especificamente, se o relógio falso não for pausado após a instalação, ele seguirá o tempo real, resultando em timers errados.

## Detalhes
Quando `page.clock.install` é chamado sem a opção `pauseAt`, o relógio falso começa a andar com o tempo real. Isso significa que qualquer timer definido no código de teste será desacelerado em relação ao tempo real, resultando em erros.

Para corrigir isso, é necessário instalar o relógio falso com `time:0` e depois pausá-lo em um ponto específico usando `pauseAt(1000)`. Depois disso, o teste pode avançar com `runFor`.

## Próximos passos
- Verificar se o relógio falso foi instalado corretamente com `time:0`.
- Pausar o relógio falso em um ponto específico usando `pauseAt(1000)`.
- Avançar o teste com `runFor` após a pausa.

## Conexões
- [[Design de Interface com Agente]]
