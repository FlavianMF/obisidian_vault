---
title: "cut -c corta por byte e quebra texto com acento em teste bash"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, feat-traycer-context-sharing]
candidate_id: "160923a7"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# cut -c corta por byte e quebra texto com acento em teste bash

## Contexto
Em testes bash, o comando `cut -c` é usado para extrair caracteres individuais de uma string. No entanto, ao lidar com texto que contém acentos, como 'é', pode ocorrer problemas.

## Detalhes
Quando se compara um prefixo de saída com acentos usando `cut -c`, o comando pode fatiar os bytes incorretamente, resultando em falso negativo. Por exemplo, comparar 'é' com 'e' usando `cut -c` pode não funcionar conforme esperado.

## Próximos passos
- Usar a fatia de string do bash (`${var:0:N}`) para extrair caracteres.
- Comparar com `has` ou `grep` para evitar problemas com acentuação.

## Conexões
- [[Design de Interface com Agente]]
