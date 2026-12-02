---
title: "Hook de medicao sem smoke test deixa a metrica vazia"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, autobuild-harness-tokens-vault]
candidate_id: "d4c6404f"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Hook de medicao sem smoke test deixa a metrica vazia

## Contexto
O hook PostToolUse foi implementado para gravar o arquivo `.used` após o uso de uma ferramenta. No entanto, durante a sessão de teste, foi observado que o arquivo `.used` não apareceu.

## Detalhes
- **Projeto**: autobuild-harness-tokens-vault
- **Origem**: agent
- **Ocorrências**: 1
- **Sessões**: 1
- **ID da Sessão**: 8b641da0-8b92-4e77-aa7c-612baf162a22

## Armadilhas
- O hook não foi testado adequadamente antes de ser implementado em produção.
- A falta de um smoke test resultou em 388 sessões pos-deploy sem o arquivo `.used`.

## Próximos passos
- Realizar um smoke test do hook com uma sessão real para garantir que o arquivo `.used` seja corretamente gravado.
- Verificar o arquivo de estado após o smoke test para confirmar a correção do problema.

## Conexões
- [[Design de Interface com Agente]]
