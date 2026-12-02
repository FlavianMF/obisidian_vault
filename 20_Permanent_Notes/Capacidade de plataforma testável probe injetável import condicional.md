---
title: "Capacidade de plataforma testável: probe injetável + import condicional"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [dart, testing, web, platform]
source_inbox: "d7e78cdc-capacidade-de-plataforma-testavel-probe-injetavel-import-con.md"
tier: "L3"
score: 0.83
provenance: sb-nightly-triage
confidence: low
---

# Capacidade de plataforma testável: probe injetável + import condicional

PlatformCapabilities.detect({isWeb, target, probe}) com probe padrão via import condicional (dart.library.js_interop): stub false na VM, versão Web com dart:js_interop_unsafe. Testes injetam isWeb/target/probe; o arquivo Web fica fora do lcov (coverage:ignore-file) e é validado pelo build Web e no navegador.

# Capacidade de plataforma testável: probe injetável + import condicional

## Contexto
A necessidade de detectar a plataforma em que a aplicação está sendo executada é crucial para garantir a compatibilidade e a funcionalidade adequada. No contexto do projeto `outlet_promo`, é necessário implementar uma função `PlatformCapabilities.detect` que possa distinguir entre ambientes Web e VM (Virtual Machine).

## Detalhes
A função `PlatformCapabilities.detect` utiliza um `probe` padrão, que pode ser injetado para determinar a plataforma. O `probe` padrão é definido via import condicional, utilizando `dart.library.js_interop` para o ambiente Web e `dart:js_interop_unsafe` para a VM.

- **VM**: Quando a aplicação está sendo executada na VM, o `probe` padrão retorna `false`, indicando que não é um ambiente Web.
- **Web**: Para o ambiente Web, o `probe` padrão utiliza `dart:js_interop_unsafe` para detectar características específicas da plataforma Web.

Os testes são injetados com valores para `isWeb`, `target`, e `probe`, garantindo que a função funcione corretamente em ambos os ambientes. O arquivo Web é configurado para ser ignorado pelo lcov (coverage:ignore-file), permitindo que o código seja validado pelo build Web e no navegador.

## Próximos passos
- Implementar a função `PlatformCapabilities.detect` conforme descrito.
- Escrever testes unitários para validar a funcionalidade da função em ambientes VM e Web.
- Configurar o lcov para ignorar o arquivo Web durante a cobertura de código.

## Conexões
- [[Design de Interface com Agente]]
