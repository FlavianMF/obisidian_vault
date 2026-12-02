---
title: "Rewrite de SPA com negação (!{...}) passa no emulador do Hosting e falha no Hosting real"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [firebase, hosting, rewrite, 404]
source_inbox: "336264a9-rewrite-de-spa-com-negacao-passa-no-emulador-do-hosting-e-fa.md"
tier: "L3"
score: 0.76
provenance: sb-nightly-triage
confidence: low
---

# Rewrite de SPA com negação (!{...}) passa no emulador do Hosting e falha no Hosting real

firebase.json com source '!/{assets,canvaskit,icons,.well-known}/**' dava 404 no emulador, mas o Hosting real devolveu 200 com index.html em /assets/x.png e /manifest.json. Emulador não prova rewrite; o smoke do preview channel pegou. Testar variação (ex. só caminhos sem extensão) no preview.

# Rewrite de SPA com negação (!{...}) passa no emulador do Hosting e falha no Hosting real

## Contexto
O projeto `outlet_promo` enfrenta um problema com rewrites em seu hosting Firebase. A configuração `firebase.json` com o source `!/{assets,canvaskit,icons,.well-known}/**` funciona corretamente no emulador do Hosting, mas falha no Hosting real, retornando 404 para certos arquivos.

## Detalhes
- **firebase.json**: 
  ```json
  {
    "hosting": {
      "public": "dist",
      "rewrites": [
        {
          "source": "!/{assets,canvaskit,icons,.well-known}/**",
          "destination": "/index.html"
        }
      ]
    }
  }
  ```
- **Problema**: 
  - Emulador: Retorna 200 com index.html para `/assets/x.png` e `/manifest.json`.
  - Hosting real: Retorna 404 para `/assets/x.png` e `/manifest.json`.

## Próximos passos
- Testar variação do rewrite, por exemplo, restringindo apenas caminhos sem extensão:
  ```json
  {
    "source": "!/{assets,canvaskit,icons,.well-known}/**",
    "destination": "/index.html"
  }
  ```
- Verificar se o problema persiste no preview channel para confirmar a reproducibilidade.

## Conexões
- [[Design de Interface com Agente]]
