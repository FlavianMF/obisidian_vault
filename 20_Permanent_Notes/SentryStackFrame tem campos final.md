---
title: "SentryStackFrame tem campos final"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [sentry_flutter, stack_trace, scrubbing, pii]
source_inbox: "96cb7e94-sentry-flutter-9-sentrystackframe-tem-campos-final.md"
tier: "L3"
score: 0.933
provenance: sb-nightly-triage
confidence: low
---

# SentryStackFrame tem campos final

preContext, postContext e vars não têm setter e copyWith usa ??, então não anulam. Para scrub de PII recrie o frame só com campos de posição e reatribua exception.stackTrace = SentryStackTrace(frames: ...).

# SentryStackFrame tem campos final

## Contexto
No projeto `flv`, estamos lidando com a integração do Sentry para Flutter. Especificamente, estamos tentando scrubbing de informações pessoalmente identificáveis (PII) da pilha de exceções.

## Detalhes
O problema ocorre porque os campos `preContext`, `postContext` e `vars` da classe `SentryStackFrame` são definidos como `final`. Isso significa que não podemos alterar seus valores após a criação do objeto. Além disso, o método `copyWith` usa o operador `??` para preencher os campos, o que pode resultar em valores não desejados se não forem explicitamente fornecidos.

## Próximos passos
Para resolver este problema, precisamos recriar o frame da pilha de exceções, mantendo apenas os campos de posição. Em seguida, podemos reatribuir o novo frame à propriedade `stackTrace` da exceção:

```dart
exception.stackTrace = SentryStackTrace(frames: [
  SentryStackFrame(
    function: frame.function,
    file: frame.file,
    line: frame.line,
    column: frame.column,
  ),
]);
```

Dessa forma, podemos garantir que a pilha de exceções não contenha informações PII.

## Conexões
- [[Design de Interface com Agente]]
