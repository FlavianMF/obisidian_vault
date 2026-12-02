---
title: "make db-start cru grava chaves locais do Supabase em log de prova"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo-ev]
candidate_id: "cc68c55d"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# make db-start cru grava chaves locais do Supabase em log de prova

## Contexto
O comando `make db-start` é usado para iniciar o banco de dados, mas ele imprime as chaves de publicação (`sb_publishable_`) e segredo (`sb_secret_`) locais no console. Se este comando for redirecionado direto para um log de evidência, essas chaves sensíveis serão gravadas, o que constitui uma armadilha de segurança.

## Detalhes
- **Comando**: `make db-start`
- **Efeitos**: Imprime as chaves `sb_publishable_` e `sb_secret_` locais no console.
- **Risco**: Gravar essas chaves em um log de evidência vaza informações sensíveis.

## Próximos passos
1. **Usar Wrapper**: Implementar um wrapper que filtre a saída do comando `make db-start`, removendo as chaves sensíveis antes de gravar no log.
2. **Mascarar Chaves**: Antes de guardar as informações no log, mascarar as chaves `sb_publishable_` e `sb_secret_`.

## Conexões
- [[Design de Interface com Agente]]
