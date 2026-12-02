---
title: "FastAPI 0.162 guarda routers incluídos como _IncludedRouter sem path"
type: trap
created: 2026-11-21
moc: "Painel de Projetos"
tags: [trap, feat-sb-projects]
candidate_id: "8cdad21a"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# FastAPI 0.162 guarda routers incluídos como _IncludedRouter sem path

## Contexto
Na versão 0.162 do FastAPI, ao incluir um router usando `app.include_router()`, o objeto retornado é `_IncludedRouter` em vez de `APIRouter`. Este objeto não possui o atributo `.path`, o que pode levar a problemas em rotas complexas.

## Detalhes
- **Problema**: Quando se itera sobre `app.routes`, `_IncludedRouter` é encontrado sem um path definido.
- **Consequência**: O método `route.matches()` retorna um escopo vazio, dificultando a verificação de rotas e a implementação de autenticação.
- **Solução**: Para iterar sobre as rotas corretamente, deve-se acessar diretamente o atributo `.routes` do `APIRouter` e usar `path_regex` para casamento.

## Próximos passos
- Atualizar a documentação para refletir este comportamento.
- Implementar verificações adicionais em testes de cobertura para garantir que rotas complexas sejam corretamente identificadas.
- Refatorar código existente que itera sobre `app.routes` para usar `.routes` e `path_regex`.

## Conexões
- [[Painel de Projetos]]
