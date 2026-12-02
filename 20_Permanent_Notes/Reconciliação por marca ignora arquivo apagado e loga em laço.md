---
title: "Reconciliação por marca ignora arquivo apagado e loga em laço"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-mvp3]
candidate_id: "9ae074e6"
tier: "L3"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Reconciliação por marca ignora arquivo apagado e loga em laço

## Contexto
O problema ocorre em um sync que utiliza a marca salva no estado para decidir o que reescrever. Este sync não recria arquivos apagados nem detecta uma troca de alvo. Além disso, uma falha fixa (pasta ausente) dentro de um step chamado em polling vira warning a cada poll.

## Detalhes
- **Projeto**: traycer-mvp3
- **Origem**: agent
- **Ocorrências**: 1
- **Sessões**: 1
- **ID da Sessão**: e9158866-ad5b-4084-bb63-641ee1fba080

## Armadilhas
1. **Arquivo Apagado**: O sync não recria arquivos apagados, o que pode levar a dados perdidos.
2. **Troca de Alvo**: O sync não detecta uma troca de alvo, resultando em reconciliações incorretas.
3. **Falha Fixa**: A falha fixa (pasta ausente) dentro do step de polling vira warning a cada poll, poluindo o log.

## Próximos Passos
1. **Guarde o Alvo na Marca**: Modifique o sync para guardar o alvo na marca para evitar a perda de dados.
2. **Cheque exists() Barato**: Adicione uma verificação barata de existência do arquivo antes de tentar reescrevê-lo.
3. **Logue a Falha Uma Vez por Run**: Implemente um mecanismo para logar a falha apenas uma vez por execução do sync, evitando poluição do log.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
