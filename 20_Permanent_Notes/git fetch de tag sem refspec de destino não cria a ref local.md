---
title: "git fetch de tag sem refspec de destino não cria a ref local"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [git, versionamento, tags]
source_inbox: "f345085d-git-fetch-de-tag-sem-refspec-de-destino-nao-cria-a-ref-local.md"
tier: "L2"
score: 0.97
provenance: sb-nightly-triage
confidence: low
---

# git fetch de tag sem refspec de destino não cria a ref local

git fetch origin refs/tags/vX só atualiza FETCH_HEAD; o checkout seguinte falha com 'invalid reference'. Use refs/tags/vX:refs/tags/vX (achado do orbita-platform, CI-CD-Pipeline §5.4).

# git fetch de tag sem refspec de destino não cria a ref local

## Contexto
Quando se usa o comando `git fetch origin refs/tags/vX`, ele atualiza apenas o `FETCH_HEAD` com as informações da tag remota, mas não cria uma referência local correspondente.

## Detalhes
O comando `git fetch origin refs/tags/vX` só atualiza o `FETCH_HEAD` com as informações da tag remota, mas não cria uma referência local correspondente. Isso significa que, ao tentar checkout para essa tag localmente, ocorrerá um erro indicando que a referência é inválida.

Para corrigir isso, é necessário usar o comando `git fetch origin refs/tags/vX:refs/tags/vX`, que cria uma referência local correspondente à tag remota.

## Próximos passos
- Verificar se o comando `git fetch origin refs/tags/vX:refs/tags/vX` resolve o problema no projeto `outlet_promo`.
- Documentar o uso correto do comando `git fetch` para tags em futuras operações de versionamento.

## Conexões
- [[Design de Interface com Agente]]
