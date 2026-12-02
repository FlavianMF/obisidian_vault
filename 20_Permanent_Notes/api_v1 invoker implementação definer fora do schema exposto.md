---
title: "api_v1 invoker + implementação definer fora do schema exposto"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, memory]
candidate_id: "f283a9d3"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# api_v1 invoker + implementação definer fora do schema exposto

## Contexto
Supabase é uma plataforma de base de dados em nuvem que oferece funcionalidades avançadas para o desenvolvimento de aplicativos. No entanto, ao lidar com segurança e privacidade dos dados, é crucial seguir práticas recomendadas para evitar vazamentos de informações.

## Detalhes
O padrão descrito envolve a implementação de funções ou métodos (`<cmd>`) no schema `api_v1` com a opção `security invoker`. Isso significa que a função é executada no contexto do usuário que a invoca, em vez de ser executada como um usuário específico (como `public.<cmd>`). O uso de `security definer` fora do schema exposto pode levar a problemas de segurança, pois o `search_path` vazio e a checagem de papel podem não estar configurados corretamente.

## Próximos passos
1. Revisar as funções no schema `api_v1` para garantir que todas estejam usando `security definer` dentro do schema.
2. Configurar o `search_path` adequadamente para evitar problemas de visibilidade de objetos.
3. Implementar checagem de papel para garantir que apenas usuários autorizados possam acessar os dados.
4. Realizar testes rigorosos para validar a segurança das funções implementadas.

## Conexões
- [[Design de Interface com Agente]]
