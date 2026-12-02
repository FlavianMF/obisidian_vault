---
title: "api_v1: casca security invoker repassa a public security definer"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, outlet_promo]
candidate_id: "54942eaa"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# api_v1: casca security invoker repassa a public security definer

## Contexto
O padrão descreve uma abordagem de segurança para APIs que utiliza views e funções invoker, garantindo que o definer da operação esteja em um esquema público, não exposto.

## Detalhes
- **Views Security Invoker**: As views são criadas com privilégios de invoker, permitindo que apenas o usuário que criou a view possa acessá-la.
- **Funções Invoker**: As funções são também criadas com privilégios de invoker, limitando o acesso ao usuário que as criou.
- **Definer em Public**: O definer da operação (usuário ou função que criou) é exposto no esquema público, não sendo exposto diretamente no schema exposto.

## Próximos passos
- Revisar a implementação atual das views e funções invoker.
- Verificar se existem lints 0028/0029 que possam ser resolvidos com esta abordagem.
- Avaliar a possibilidade de revogar permissões de escrita nas tabelas para usuários não autorizados.

## Conexões
- [[Design de Interface com Agente]]
