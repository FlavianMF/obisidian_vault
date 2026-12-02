---
title: "FastAPI 422 tem dois formatos de detail"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, flows-editor]
candidate_id: "a52abeea"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# FastAPI 422 tem dois formatos de detail

## Contexto
No FastAPI, o erro HTTP 422 (Unprocessable Entity) pode ser retornado em duas formas diferentes dependendo da origem do erro. Um erro gerado explicitamente com `HTTPException(422)` devolve o campo `detail` como uma string. Por outro lado, erros de validação de corpo ou caminho, causados pelo pydantic, retornam `detail` como uma lista de dicionários, cada um contendo informações sobre um erro específico.

## Detalhes
- **Formato 1 (HTTPException(422))**: O campo `detail` é uma string.
- **Formato 2 (Validação pydantic)**: O campo `detail` é uma lista de dicionários, com URLs para mais informações em [errors.pydantic.dev](https://errors.pydantic.dev).

## Próximos passos
1. Atualizar o contrato de API para incluir ambos os formatos possíveis de `detail`.
2. Atualizar as fixtures para testar corretamente ambos os formatos.
3. Documentar a diferença entre os dois formatos em qualquer documentação relevante.

## Conexões
- [[Design de Interface com Agente]]
