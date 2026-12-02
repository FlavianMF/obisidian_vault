---
title: "flutter gen-l10n não roda sozinho local ao mudar arb"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo]
candidate_id: "8e9362ae"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# flutter gen-l10n não roda sozinho local ao mudar arb

# Flutter gen-l10n não roda sozinho local ao mudar arb

## Contexto
O problema ocorre quando se usa `generate:true` em um script de teste do Flutter no container, e a adição de uma nova chave ao arquivo `.arb` (arquivo de localização) não resulta na regeneração automática de `app_localizations`. Isso leva a falhas de compilação devido a getters inexistentes.

## Detalhes
- **Projeto**: outlet_promo
- **Fonte**: agent

### Problema
Ao adicionar uma nova chave ao arquivo `.arb`, o Flutter não regenera automaticamente o `app_localizations`, resultando em falhas de compilação.

### Solução
É necessário rodar manualmente o comando `flutter gen-l10n` no app antes de executar os testes ou golden files.

### Considerações
No CI, o checkout limpo gera corretamente o `app_localizations`, o que sugere que a configuração do CI pode estar correta. No entanto, localmente, é necessário garantir que o comando `flutter gen-l10n` seja executado manualmente para evitar falhas de compilação.

## Próximos passos
- Verificar se a configuração local do Flutter está correta.
- Adicionar um passo manual no pipeline local para rodar `flutter gen-l10n` antes dos testes.
- Documentar o problema e a solução para evitar futuras ocorrências.

## Conexões
- [[Design de Interface com Agente]]
