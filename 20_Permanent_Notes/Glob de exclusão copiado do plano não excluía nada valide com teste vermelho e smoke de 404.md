---
title: "Glob de exclusão copiado do plano não excluía nada: valide com teste vermelho e smoke de 404"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [outlet_promo, regex, test, smoke]
source_inbox: "37a844da-glob-de-exclusao-copiado-do-plano-nao-excluia-nada-valide-co.md"
tier: "L3"
score: 0.687
provenance: sb-nightly-triage
confidence: low
---

# Glob de exclusão copiado do plano não excluía nada: valide com teste vermelho e smoke de 404

O glob !(a|b) do plano não excluía nem no emulador. Cubra cada exclusão com teste da regex em tool/test e smoke que checa 404 de asset inexistente e de /manifest.json do admin.

# Glob de exclusão copiado do plano não excluía nada: valide com teste vermelho e smoke de 404

## Contexto
O glob !(a|b) do plano não excluía nem no emulador. É necessário validar se cada exclusão está sendo aplicada corretamente.

## Detalhes
- **Projeto**: outlet_promo
- **Fonte**: agent

## Armadilhas
- O glob !(a|b) pode não estar funcionando conforme esperado.
- É importante garantir que cada exclusão seja testada adequadamente.

## Próximos passos
1. Criar testes da regex em `tool/test` para cada exclusão.
2. Executar smoke tests que verifiquem 404 de assets inexistentes.
3. Verificar 404 de `/manifest.json` do admin.

## Conexões
- [[Design de Interface com Agente]]
