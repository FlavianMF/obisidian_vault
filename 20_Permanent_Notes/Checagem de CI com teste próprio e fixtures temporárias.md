---
title: "Checagem de CI com teste próprio e fixtures temporárias"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [ci, testing, automation, outlet_promo]
source_inbox: "2a23d3ac-checagem-de-ci-com-teste-proprio-e-fixtures-temporarias.md"
tier: "L3"
score: 0.86
provenance: sb-nightly-triage
confidence: low
---

# Checagem de CI com teste próprio e fixtures temporárias

Scripts de guarda ganham tool/test/check_scripts_test.sh: mktemp -d + trap, casos que devem falhar e passar, e a prova de vermelho antes de o script existir. Fixtures nunca no repo, senão o próprio check as acha.

# Checagem de CI com teste próprio e fixtures temporárias

## Contexto
Scripts de guarda (arb, kIsWeb fora do core) ganham tool/test/check_scripts_test.sh: mktemp -d + trap, casos que devem falhar e passar, e a prova de vermelho antes de o script existir. Fixtures nunca no repo, senão o próprio check as acha.

## Detalhes
O objetivo é garantir que os scripts de guarda estejam funcionando corretamente em diferentes cenários. Para isso, foi criado um script chamado `check_scripts_test.sh` que utiliza `mktemp -d + trap` para criar diretórios temporários e garantir que o script seja limpo após a execução.

O script inclui casos de teste que devem falhar e passar, garantindo que a prova de vermelho (ou seja, a detecção de falhas) funcione corretamente. Além disso, é recomendado que os fixtures não sejam armazenados no repositório, pois isso pode levar à detecção automática do próprio check.

## Próximos passos
- Implementar o script `check_scripts_test.sh` em todos os scripts de guarda relevantes.
- Realizar testes manuais para garantir que o script está funcionando conforme esperado.
- Monitorar o CI para verificar a detecção de falhas correta.

## Conexões
- [[Design de Interface com Agente]]
