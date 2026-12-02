---
title: "Supabase Edge Function não serve HTML no domínio padrão"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo]
candidate_id: "fe5d1f08"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Supabase Edge Function não serve HTML no domínio padrão

## Contexto
No projeto `outlet_promo`, estamos utilizando Supabase Edge Functions para processar lógica de negócios em tempo real. No entanto, ao tentar servir conteúdo HTML diretamente da Edge Function no domínio padrão, a resposta é retornada como `text/plain` em vez de `text/html`.

## Detalhes
- **Problema**: A Edge Function retorna `text/plain` ao invés de `text/html`.
- **Impacto**: Páginas públicas (ex.: descadastro de e-mail) que dependem da Edge Function para gerar conteúdo HTML não funcionam corretamente.
- **Solução**: A ação deve ser realizada na Edge Function, e em seguida, o resultado deve ser redirecionado para uma página estática do Hosting.

## Próximos passos
1. Verificar a configuração da Edge Function para garantir que ela esteja retornando o tipo de conteúdo correto.
2. Implementar um redirecionamento 302 da Edge Function para uma página estática do Hosting.
3. Testar a funcionalidade para garantir que tudo está funcionando conforme esperado.

## Conexões
- [[Design de Interface com Agente]]
