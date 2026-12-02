---
title: "Stub de PATH que le stdin consome o stdin do script testado"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, flv]
candidate_id: "249b8a19"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Stub de PATH que le stdin consome o stdin do script testado

## Contexto
Durante os testes de bash, foram identificados problemas com stubs que gravam argv e stdin. Especificamente, quando o stdin é redirecionado de um arquivo, o stub de dirname/rm consome o arquivo, resultando em o script ler um stdin vazio.

## Detalhes
- **Tipo**: trap
- **Projeto**: flv
- **Fonte**: agent
- **Ocorrências**: 1
- **Sessões**: 1
- **ID da Sessão**: cddbca35-59ef-479d-a1bb-1034f6f7f543

## Armadilhas
- Quando o stdin é redirecionado de um arquivo, o stub de dirname/rm consome o arquivo, resultando em o script ler um stdin vazio.

## Próximos passos
- Implementar uma verificação para capturar stdin apenas quando for pipe (-p /dev/stdin).
- Fixar o PATH real no psql falso para evitar que ele logue a própria saída do env.

## Conexões
- [[Design de Interface com Agente]]
