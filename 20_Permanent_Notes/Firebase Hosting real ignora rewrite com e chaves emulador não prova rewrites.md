---
title: "Firebase Hosting real ignora rewrite com '!' e chaves; emulador não prova rewrites"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [firebase, hosting, rewrite, emulador, preview channel]
source_inbox: "46fc6915-firebase-hosting-real-ignora-rewrite-com-e-chaves-emulador-n.md"
tier: "L3"
score: 0.947
provenance: sb-nightly-triage
confidence: low
---

# Firebase Hosting real ignora rewrite com '!' e chaves; emulador não prova rewrites

source com negação (!{...}) devolve index.html 200 no Hosting real mas exclui no emulador. Use rewrite com regex RE2 (^/[^.]*$: só caminho sem ponto) e prove no preview channel, não no emulador.

# Firebase Hosting real ignora rewrite com '!' e chaves; emulador não prova rewrites

## Contexto
O problema ocorre com o Firebase Hosting, onde regras de rewrite definidas no arquivo `firebase.json` não são aplicadas corretamente. Especificamente, a negação (`!{...}`) no rewrite é ignorada no Hosting real, mas funciona no emulador.

## Detalhes
- **Regra de rewrite**: A regra de rewrite que está causando o problema é algo como `!{source: "**", destination: "/index.html"}`.
- **Comportamento no Hosting real**: Quando a negação é usada, o Hosting real retorna `index.html` para todas as solicitações, independentemente da rota.
- **Comportamento no emulador**: No emulador, a regra de rewrite funciona conforme esperado, excluindo certas rotas.

## Próximos passos
1. **Provar no preview channel**: Use uma regra de rewrite com regex RE2 (`^/[^.]*$: só caminho sem ponto`) e verifique se o problema persiste no Hosting real.
2. **Documentar**: Documentar o comportamento observado em ambos os ambientes (real e emulador) para futuras referências.
3. **Testar em produção**: Após a validação no preview channel, realizar testes adicionais em um ambiente de produção para garantir que o problema foi resolvido.

## Conexões
- [[Design de Interface com Agente]]
