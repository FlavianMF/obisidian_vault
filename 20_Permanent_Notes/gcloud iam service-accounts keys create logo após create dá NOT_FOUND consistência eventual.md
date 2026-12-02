---
title: "gcloud iam service-accounts keys create logo após create dá NOT_FOUND (consistência eventual)"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [gcloud, service-accounts, keys, retry, sleep]
source_inbox: "1f198ee1-gcloud-iam-service-accounts-keys-create-logo-apos-create-da.md"
tier: "L3"
score: 0.967
provenance: sb-nightly-triage
confidence: low
---

# gcloud iam service-accounts keys create logo após create dá NOT_FOUND (consistência eventual)

SA recém-criada pode não estar visível por alguns segundos; keys create falha com 'Service account ... does not exist'. Solução: retry com sleep (6x5s) no script, ou rerodar.

# gcloud iam service-accounts keys create logo após create dá NOT_FOUND (consistência eventual)

## Contexto
Quando se tenta criar uma chave para uma conta de serviço recém-criada usando o comando `gcloud iam service-accounts keys create`, ocorre um erro `NOT_FOUND` indicando que a conta de serviço não existe.

## Detalhes
A causa desse problema é a consistência eventual do sistema. Quando uma nova conta de serviço é criada, ela pode não estar imediatamente visível para todas as operações. Isso leva à falha no comando `gcloud iam service-accounts keys create`, que tenta criar uma chave para uma conta que ainda não foi registrada.

## Próximos passos
1. **Retry com sleep**: Implementar um retry loop no script, com 6 tentativas a cada 5 segundos.
2. **Rerodar o comando**: Se o retry falhar, rerodar o comando `gcloud iam service-accounts keys create` manualmente.

Essas soluções devem ajudar a superar a inconsistência eventual e permitir a criação de chaves para contas de serviço recém-criadas.

## Conexões
- [[Design de Interface com Agente]]
