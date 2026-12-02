---
title: "Leitura silenciosa antiga sobrescreve estado novo no AccountSession"
type: concept
created: 2026-11-13
moc: "Design de Interface com Agente"
tags: [accountsession, leitura_silenciosa, estado_novo]
source_inbox: "72779a9c-leitura-silenciosa-antiga-sobrescreve-estado-novo-no-account.md"
tier: "L3"
score: 0.723
provenance: sb-nightly-triage
confidence: low
---

# Leitura silenciosa antiga sobrescreve estado novo no AccountSession

Comparar so _evaluation nao basta: uma releitura em voo termina depois de acceptTerms e restaura o estado velho. Use contador _reads por leitura e aplique o resultado so se nao mudou. Teste com Completer.

# Leitura silenciosa antiga sobrescreve estado novo no AccountSession

## Contexto
Durante a onboarding do projeto `feat-prd2-3-onboarding`, foi identificado um comportamento inesperado relacionado à leitura silenciosa de dados em uma sessão do `AccountSession`. Especificamente, após o usuário aceitar os termos (`acceptTerms`), uma leitura subsequente sobrescreve o estado atual da sessão com um valor antigo.

## Detalhes
- **Tipo**: Trap
- **Projeto**: `feat-prd2-3-onboarding`
- **Fonte**: Agent
- **Contagem**: 1
- **Sessões**: 1
- **IDs de Sessão**: `a8c7edf2-f5ec-4fd3-9b45-0072fbc5326e`

## Armadilhas
- A comparação simples de `_evaluation` não é suficiente para detectar se a leitura foi realizada.
- A leitura em voo termina após `acceptTerms`, restaurando o estado antigo da sessão.

## Próximos passos
- Implementar um contador `_reads` para cada leitura.
- Aplicar o resultado da leitura apenas se o estado da sessão não tiver mudado.
- Realizar testes com a funcionalidade `Completer` para validar a correção do comportamento.

## Conexões
- [[Design de Interface com Agente]]
