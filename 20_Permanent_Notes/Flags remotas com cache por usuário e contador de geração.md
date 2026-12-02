---
title: "Flags remotas com cache por usuário e contador de geração"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [outlet_promo, flags, cache, user_session]
source_inbox: "60caefe2-flags-remotas-com-cache-por-usuario-e-contador-de-geracao.md"
tier: "L3"
score: 0.81
provenance: sb-nightly-triage
confidence: low
---

# Flags remotas com cache por usuário e contador de geração

Cache {userId, values} em chave versionada (flags.v2), ignorado sem sessão ou com outro usuário; refresh guarda o dono do fetch em voo e descarta o resultado se a geração ou o usuário mudou (logout, signInWithOtp de outra conta). Remover cache corrompido em vez de reportar a cada abertura.

# Flags remotas com cache por usuário e contador de geração

## Contexto
A implementação de flags remotas é crucial para controlar dinamicamente o comportamento do aplicativo. No projeto `outlet_promo`, é necessário garantir que as flags sejam atualizadas em tempo real e que o cache seja gerenciado adequadamente para evitar inconsistências.

## Detalhes
- **Cache Versionada**: As flags são armazenadas em uma chave versionada (`flags.v2`), onde a versão inclui o `userId` e um contador de geração.
- **Sem Sessão ou Outro Usuário**: O cache é ignorado se não houver sessão ativa ou se o usuário for diferente do dono do cache.
- **Refresh com Voo**: Quando uma flag é atualizada, o dono da sessão que fez o fetch é armazenado em voo. Se a geração da flag ou o `userId` mudar, o resultado do cache é descartado.
- **Remoção de Cache Corrompido**: Em vez de reportar erros a cada abertura, o cache corrompido deve ser removido para evitar problemas futuros.

## Próximos Passos
1. Implementar a lógica de cache versionada em `flags.v2`.
2. Adicionar verificações para ignorar o cache sem sessão ou com outro usuário.
3. Implementar o armazenamento do dono da sessão em voo.
4. Testar a remoção de cache corrompido em diferentes cenários.

## Conexões
- [[Design de Interface com Agente]]
