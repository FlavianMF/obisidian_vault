---
title: "Aviso de versão nova do PWA não aparece em rerun do mesmo SHA"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [pwa, sw.js, rerun, sha, versioning]
source_inbox: "fe305b02-aviso-de-versao-nova-do-pwa-nao-aparece-em-rerun-do-mesmo-sh.md"
tier: "L3"
score: 0.867
provenance: sb-nightly-triage
confidence: low
---

# Aviso de versão nova do PWA não aparece em rerun do mesmo SHA

sw.js carimbado com hash do conteúdo do build; rerun do mesmo SHA mantém o run_number e gera o mesmo carimbo. Testar 'versão nova' exige commit com mudança real.

# Aviso de versão nova do PWA não aparece em rerun do mesmo SHA

## Contexto
O problema ocorre quando se tenta reexecutar um build do PWA (Progressive Web App) com o mesmo SHA (Secure Hash Algorithm), mas a versão nova do PWA não é detectada.

## Detalhes
- **sw.js**: O arquivo de service worker (`sw.js`) é carimbado com um hash que representa o conteúdo do build.
- **rerun do mesmo SHA**: Quando se reexecuta um build com o mesmo SHA, o `run_number` permanece o mesmo e o carimbo em `sw.js` não muda.
- **Versão nova**: Para detectar uma versão nova do PWA, é necessário realizar um commit com uma mudança real no código.

## Próximos passos
1. Realizar um commit com uma mudança real no código.
2. Reexecutar o build para verificar se a versão nova do PWA é detectada corretamente.

## Conexões
- [[Design de Interface com Agente]]
