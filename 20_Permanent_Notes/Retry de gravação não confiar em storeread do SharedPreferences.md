---
title: "Retry de gravação: não confiar em store.read() do SharedPreferences"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [android, sharedpreferences, retry]
source_inbox: "83555fee-retry-de-gravacao-nao-confiar-em-store-read-do-sharedprefere.md"
tier: "L3"
score: 0.93
provenance: sb-nightly-triage
confidence: low
---

# Retry de gravação: não confiar em store.read() do SharedPreferences

SharedPreferences atualiza o cache em memória antes da escrita na plataforma; se a gravação falha, read() já devolve o valor novo. Para regravar depois de falha, o controller guarda flag _writeFailed em vez de comparar com read(). Fakes de teste que só mudam read() no sucesso escondem o bug.

# Retry de gravação: não confiar em store.read() do SharedPreferences

## Contexto
No projeto `outlet_promo`, foi identificado um problema relacionado à gravação de dados usando `SharedPreferences`. O bug ocorre quando a gravação falha, e o método `store.read()` retorna um valor que não reflete a situação real.

## Detalhes
O `SharedPreferences` atualiza o cache em memória imediatamente após uma tentativa de escrita. Se a gravação falhar, o método `read()` já devolve o valor atualizado do cache, em vez do valor armazenado na plataforma. Para lidar com essa situação, o controller guarda uma flag `_writeFailed` em vez de comparar o valor retornado por `read()` com o valor esperado.

## Próximos passos
- Implementar um mecanismo para regravar os dados após a falha da primeira tentativa.
- Criar testes que simulam a falha da gravação e verifiquem se o bug é corrigido.
- Documentar o comportamento do `SharedPreferences` e a lógica de retry no controller.

## Conexões
- [[Design de Interface com Agente]]
