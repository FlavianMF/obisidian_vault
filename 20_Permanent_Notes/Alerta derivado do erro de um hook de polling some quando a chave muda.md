---
title: "Alerta derivado do erro de um hook de polling some quando a chave muda"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-stellar-beaver-475de3cf1b9e]
candidate_id: "65c4ae02"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Alerta derivado do erro de um hook de polling some quando a chave muda

## Contexto
No React, o hook `usePolling` é frequentemente usado para realizar requisições periódicas. Quando a chave (`key`) ou o estado de ativação (`enabled`) do hook muda, o erro armazenado em `poll.error` pode ser limpo, resultando em um alerta que "pisca e some".

## Detalhes
O problema ocorre porque o efeito do `usePolling` chama `setError(null)` quando a chave ou o estado de ativação mudam. Isso significa que o erro armazenado é resetado, e qualquer alerta baseado nesse erro pode desaparecer rapidamente.

Para resolver esse problema, é recomendável guardar o aviso em um estado próprio, separado do estado do hook `usePolling`. Dessa forma, mesmo que o erro seja resetado, o alerta persistirá até que seja explicitamente fechado.

## Próximos passos
1. Refatorar o código para armazenar o aviso em um estado próprio.
2. Atualizar os testes para garantir que o comportamento do alerta seja corretamente capturado pelo `findByText` do Testing Library.
3. Revisar a documentação do hook `usePolling` para incluir informações sobre esse comportamento e como evitar o "pisca e some" do alerta.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
