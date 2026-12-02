---
title: "Expor só api_v1 no Supabase quebra PWA em cache"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, memory]
candidate_id: "3555aded"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Expor só api_v1 no Supabase quebra PWA em cache

## Contexto
Ao expor apenas o schema `api_v1` no Supabase, os clientes que usam a versão antiga da API (`public`) recebem um erro 406 (Not Acceptable) do PostgREST, especificamente o erro `PGRST106`. Isso ocorre porque o cliente espera a resposta em `Accept-Profile: public`, mas a nova configuração só suporta `api_v1`.

## Detalhes
- **Projeto**: memory
- **Fonte**: agent

### Ordem do Deploy
1. **Migrations**: Atualizar as migrações para o novo schema.
2. **PATCH /v1/projects/{ref}/postgrest**: Atualizar a configuração do PostgREST para suportar apenas `api_v1`.
3. **Smoke Test**: Realizar testes de fumaça para garantir que o PWA funcione corretamente com a nova configuração.
4. **Apps Deployment**: Deploy das aplicações que dependem da API.

## Próximos Passos
- Verificar se é possível alterar a versão do cliente para `api_v1` para evitar o erro 406.
- Implementar uma estratégia de migração suave para minimizar impacto no PWA.
- Documentar o processo de deploy e as considerações de compatibilidade.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
