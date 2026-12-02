---
title: "redirectTo validado com WHATWG URL e enviado cru ao GoTrue (Go net/url)"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [security, validation, url-parsing, gotrue]
source_inbox: "949c8f50-redirectto-validado-com-whatwg-url-e-enviado-cru-ao-gotrue-g.md"
tier: "L3"
score: 0.92
provenance: sb-nightly-triage
confidence: low
---

# redirectTo validado com WHATWG URL e enviado cru ao GoTrue (Go net/url)

Parsers divergem em barra invertida, tab, newline e userinfo. Rejeitar barra invertida, espaços e controles antes de parsear e enviar ao GoTrue a forma canônica (new URL(x).href), comparando a origem com allow-list por igualdade exata.

# redirectTo validado com WHATWG URL e enviado cru ao GoTrue (Go net/url)

## Contexto

O problema envolve o redirecionamento de URLs em uma aplicação que usa o GoTrue para autenticação. O GoTrue utiliza a biblioteca `net/url` do Go para parsear URLs, mas há divergências entre os parsers em relação a caracteres como barra invertida (`\`), tabulação (`\t`), nova linha (`\n`) e userinfo.

## Detalhes

1. **Divergências de Parser**: A biblioteca `net/url` do Go diverge em como interpreta certos caracteres, como barra invertida, tabulação, nova linha e userinfo.
2. **Rejeição de Caracteres Indesejados**: Antes de enviar a URL ao GoTrue, é necessário rejeitar caracteres que possam ser considerados indesejados, como barra invertida (`\`), espaços e controles.
3. **Forma Canônica**: A URL deve ser convertida para sua forma canônica usando `new URL(x).href`, garantindo que a URL esteja em um formato consistente.
4. **Comparação com Allow-List**: A origem da URL deve ser comparada com uma allow-list por igualdade exata, garantindo que apenas URLs permitidas sejam processadas.

## Próximos Passos

1. **Implementar Validação de URL**: Adicionar uma função para validar a URL, rejeitando caracteres indesejados.
2. **Converter para Forma Canônica**: Usar `new URL(x).href` para converter a URL para sua forma canônica.
3. **Comparação com Allow-List**: Implementar a comparação da origem da URL com a allow-list por igualdade exata.
4. **Testes Unitários**: Escrever testes unitários para garantir que a validação e o processamento da URL estejam funcionando corretamente.

## Conexões
- [[Design de Interface com Agente]]
