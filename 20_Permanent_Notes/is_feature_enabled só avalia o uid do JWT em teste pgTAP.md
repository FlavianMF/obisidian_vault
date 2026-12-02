---
title: "is_feature_enabled só avalia o uid do JWT em teste pgTAP"
type: concept
created: 2026-11-13
moc: "Design de Interface com Agente"
tags: [feature-flag, jwt, pgTAP]
source_inbox: "48ee75b6-is-feature-enabled-so-avalia-o-uid-do-jwt-em-teste-pgtap.md"
tier: "L3"
score: 0.777
provenance: sb-nightly-triage
confidence: low
---

# is_feature_enabled só avalia o uid do JWT em teste pgTAP

public.is_feature_enabled(key, uid) devolve falso para uid diferente do auth.uid(). Em pgTAP, reset role não limpa request.jwt.claims: ajuste o claim sub por usuário antes de chamar funções que checam flag, senão o resultado muda sem erro.

# is_feature_enabled só avalia o uid do JWT em teste pgTAP

## Contexto
A função `public.is_feature_enabled(key, uid)` é usada para verificar se uma funcionalidade está habilitada para um usuário específico. No entanto, em testes usando pgTAP, a função não considera corretamente o valor de `request.jwt.claims.sub` quando o role é resetado.

## Detalhes
- **Função**: `public.is_feature_enabled(key, uid)`
- **Problema**: A função retorna `falso` para um `uid` diferente do `auth.uid()`, o que não é o comportamento esperado.
- **Causa**: Em pgTAP, resetar o role não limpa corretamente os claims do JWT, resultando em valores incorretos sendo usados pela função.

## Armadilhas
- **Ajuste de Claims**: Antes de chamar funções que checam a flag, é necessário ajustar o claim `sub` para o usuário correto.
- **Verificação de Role**: Certificar-se de que o role está resetado corretamente antes de executar testes.

## Próximos Passos
1. **Ajuste do Claim**: Implementar um passo no pgTAP para ajustar o claim `sub` antes de chamar funções que checam a flag.
2. **Testes Adicionais**: Executar testes adicionais para garantir que o ajuste do claim está funcionando corretamente.
3. **Documentação**: Atualizar a documentação para incluir informações sobre como ajustar os claims em pgTAP.

## Conexões
- [[Design de Interface com Agente]]
