---
title: Revisores achando bug que teste de mock síncrono mascara
type: pattern
tags: [flutter, testing, mock, concurrency]
created: 2026-11-09
summary: Fake síncrono esconde corrida: use Completer para forçar sobreposição real em testes de gate/fila.
confidence: low
provenance: sb-nightly-triage
---

# Revisores achando bug que teste de mock síncrono mascara

## Contexto
Os revisores do Flutter encontraram um bug relacionado aos testes de mock síncronos. O problema é que o uso de mocks síncronos pode mascarar problemas de concorrência, como corridas entre threads.

## Detalhes
O bug foi identificado durante a execução de `flutter-reviewer` e `/code-review` no worktree. O `make check` não detectou esses problemas, o que levanta dúvidas sobre a eficácia do teste atual.

A solução sugerida é usar `Completer` para forçar a sobreposição real em testes de gate/fila, permitindo que os problemas de concorrência sejam mais evidentes e facilmente identificados.

## Próximos passos
- Implementar a solução usando `Completer`.
- Re-executar os testes para verificar se o problema foi resolvido.
- Atualizar a documentação sobre melhores práticas de teste em Flutter.
