---
title: "Teste de wiring de main.dart só existe se o objeto morar num widget"
type: concept
created: 2026-11-13
moc: "Design de Interface com Agente"
tags: [flutter, testing, supabase]
source_inbox: "a26cc9bd-teste-de-wiring-de-main-dart-so-existe-se-o-objeto-morar-num.md"
tier: "L3"
score: 0.627
provenance: sb-nightly-triage
confidence: low
---

# Teste de wiring de main.dart só existe se o objeto morar num widget

main.dart não é testável sem Supabase. Ligar StatusRefresh no initState/dispose do ConsumerApp permite teste de fiação com pumpConsumer e mutação que remove o start(). No zsh, echo =====X falha com 'not found': evite separadores com = em comandos.

# Teste de wiring de main.dart só existe se o objeto morar num widget

## Contexto
O problema descrito ocorre quando tentamos testar a fiação de `main.dart` sem a presença de Supabase. A fiação não é direta e requer que o objeto esteja dentro de um widget para ser testado.

## Detalhes
- **Problema**: `main.dart` não é testável sem Supabase.
- **Solução**: Ligar `StatusRefresh` no `initState`/`dispose` do `ConsumerApp` permite que o teste de fiação seja realizado usando `pumpConsumer` e a mutação que remove o `start()`.
- **Observação**: No zsh, `echo =====X` falha com 'not found' porque evite separadores com `=` em comandos.

## Próximos passos
- Verificar se a fiação de `main.dart` pode ser testada sem Supabase.
- Implementar a solução descrita acima.
- Testar o comando `echo =====X` no zsh para evitar problemas futuros.

## Conexões
- [[Design de Interface com Agente]]
