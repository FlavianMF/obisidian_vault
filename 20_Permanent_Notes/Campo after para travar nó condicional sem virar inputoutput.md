---
title: "Campo after para travar nó condicional sem virar input/output"
type: concept
created: 2026-11-13
moc: "Metodologia de Projetos"
tags: [grafo de fluxo YAML, nó condicional, dependência de ordem, agents/flows/ecc-dev.yaml]
source_inbox: "7ccd1bf6-campo-after-para-travar-no-condicional-sem-virar-input-outpu.md"
tier: "L3"
score: 0.663
provenance: sb-nightly-triage
confidence: low
---

# Campo after para travar nó condicional sem virar input/output

Em grafo de fluxo YAML, o campo after opcional permite modelar dependências de ordem mesmo quando um nó condicional é pulado.

# Campo after para travar nó condicional sem virar input/output

## Contexto
Em projetos que utilizam grafos de fluxo YAML, especialmente em ambientes de automação e integração contínua (CI/CD), é comum a necessidade de modelar dependências entre etapas. No entanto, quando um nó condicional é pulado (por exemplo, em uma revisão aprovada), a dependência de ordem pura (como um commit após uma revisão) não pode ser simplesmente modelada por inputs/outputs.

## Detalhes
O campo `after` é opcional e permite que um nó seja marcado como satisfeito mesmo se o nó listado for pulado. Isso resolve o problema de violar a regra 'toda entrada é saída de outro nó', permitindo que dependências complexas sejam modeladas corretamente.

## Próximos passos
- Revisar a implementação do campo `after` em `agents/flows/ecc-dev.yaml`.
- Atualizar documentação para incluir informações sobre o uso do campo `after`.
- Realizar testes adicionais para garantir que o campo funcione conforme esperado em diferentes cenários.

## Conexões
- [[Metodologia de Projetos]]
