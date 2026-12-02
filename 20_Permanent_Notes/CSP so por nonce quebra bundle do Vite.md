---
title: "CSP so por nonce quebra bundle do Vite"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-stellar-beaver-475de3cf1b9e]
candidate_id: "906c3be2"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# CSP so por nonce quebra bundle do Vite

## Contexto
O problema ocorre quando o servidor utiliza uma política de segurança de conteúdo (CSP) com `default-src 'none'` e `script-src 'nonce-X'`. Isso bloqueia o bundle do Vite, pois as tags `<script type=module>` e `<link>` geradas pelo Vite não contêm o nonce necessário. Além disso, os chunks de import() exigem a diretiva `strict-dynamic`, e o Vite embute assets pequenos como data: URI, que são barrados pelas diretrizes `img-src` e `font-src`.

## Detalhes
- **CSP**: `default-src 'none' script-src 'nonce-X'`
- **Problema**: Tags `<script type=module>` e `<link>` sem nonce.
- **Chunks de import()**: Requerem `strict-dynamic`.
- **Assets embutidos**: Data: URI barrados por `img-src` e `font-src`.

## Armadilhas
- **Testes de pytest**: Não detectam violação de CSP, resultando em passagem da suite.
- **Smoke de navegador (Playwright)**: Identifica a falha corretamente.

## Próximos passos
- Reescrever as tags injetando o nonce no servidor.
- Afrouxar a política CSP para `script-src 'self'`.

## Conexões
- [[Design de Interface com Agente]]
