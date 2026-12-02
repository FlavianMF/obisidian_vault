---
title: "SPA Vite commitada servida pelo FastAPI com CSP por nonce"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, traycer-stellar-beaver-475de3cf1b9e]
candidate_id: "1967d927"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# SPA Vite commitada servida pelo FastAPI com CSP por nonce

## Contexto
O projeto `traycer-stellar-beaver-475de3cf1b9e` utiliza um bundle único para sua aplicação SPA, servida via FastAPI. O objetivo é garantir que o CSP (Content Security Policy) seja respeitado, especialmente a diretiva `style-src`.

## Detalhes
- **SPA**: A aplicação é uma Single Page Application.
- **Vite**: Utilizado para construir o bundle da SPA.
- **FastAPI**: Servidor responsável por servir a aplicação.
- **CSP com nonce**: O CSP é configurado para permitir scripts e estilos dinâmicos usando um nonce.
  - O servidor lê `dist/index.html` uma vez.
  - Injeta um nonce em todas as tags `<script>` e `<link>`.
  - Substitui `__TOKEN__` pela requisição atual.
- **Rebuild**: Após rebuildar o projeto, reinicie o servidor para garantir que as alterações sejam refletidas.

## Próximos passos
- Verificar se a implementação do CSP com nonce está funcionando conforme esperado.
- Realizar testes para garantir que React Flow e estilos inline não violam a diretiva `style-src`.
- Monitorar logs para detectar quaisquer `securitypolicyviolation` e ajustar o CSP conforme necessário.

## Conexões
- [[Design de Interface com Agente]]
