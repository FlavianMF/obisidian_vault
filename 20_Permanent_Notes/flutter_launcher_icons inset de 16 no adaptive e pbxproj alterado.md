---
title: "flutter_launcher_icons: inset de 16% no adaptive e pbxproj alterado"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, outlet_promo]
candidate_id: "03ca17ba"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# flutter_launcher_icons: inset de 16% no adaptive e pbxproj alterado

## Contexto
O pacote `flutter_launcher_icons` é usado para gerar ícones para diferentes plataformas, incluindo Android e iOS. No entanto, ele pode causar problemas ao alterar o inset do ícone adaptativo em 16% (resultando em um desenho que ocupa apenas 68% da área disponível).

## Detalhes
- **Inset de 16%**: O pacote põe o ícone adaptativo em um inset de 16%, o que significa que apenas 68% da área disponível é ocupada pelo ícone. Para corrigir isso, a imagem-mestre deve ser dimensionada para a zona segura de 66/108 já descontando o inset.
- **Modificação do project.pbxproj**: O pacote também reescreve a propriedade `ASSETCATALOG_COMPILER_GENERATE_SWIFT_ASSET_SYMBOL_EXTENSIONS` no arquivo `project.pbxproj` do iOS. Para evitar problemas futuros, é recomendável revertê-lo usando o comando `git checkout`.

## Próximos passos
1. **Dimensionar a imagem-mestre**: Ajuste a imagem-mestre para a zona segura de 66/108 já descontando o inset de 16%.
2. **Reverter a modificação do project.pbxproj**: Execute `git checkout` para reverter a propriedade `ASSETCATALOG_COMPILER_GENERATE_SWIFT_ASSET_SYMBOL_EXTENSIONS`.

## Conexões
- [[Design de Interface com Agente]]
