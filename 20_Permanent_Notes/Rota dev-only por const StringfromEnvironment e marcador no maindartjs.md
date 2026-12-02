---
title: "Rota dev-only por const String.fromEnvironment e marcador no main.dart.js"
type: pattern
created: 2026-11-21
moc: "Tecnologias Web"
tags: [pattern, outlet_promo]
candidate_id: "2cb62d22"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Rota dev-only por const String.fromEnvironment e marcador no main.dart.js

## Contexto
A necessidade de criar uma rota que seja acessível apenas em ambiente de desenvolvimento é comum em projetos Flutter. A utilização de `const String.fromEnvironment` permite definir variáveis de ambiente que podem ser usadas para controlar o comportamento do código em diferentes ambientes.

## Detalhes
- **kShowcaseEnabled**: É uma constante que, quando definida como `true`, remove a vitrine do build do dart2js.
- **main.dart.js**: O arquivo JavaScript gerado pelo build do Flutter que contém a lógica da aplicação.
- **build_web.sh**: Script usado para compilar e construir a aplicação web.
- **--dart-define=APP_ENV=dev**: Parâmetro usado para definir a variável de ambiente `APP_ENV` como `dev`, permitindo que o código condicionalmente execute rotas dev-only.

## Próximos passos
- Testar a rota com e sem a definição da variável de ambiente `APP_ENV=dev`.
- Verificar se o build_web.sh falha corretamente quando o marcador único não está presente em ambientes de produção.

## Conexões
- [[Tecnologias Web]]
