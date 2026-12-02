---
title: "Anel de foco afastado em botão Flutter com strokeAlign maior que 1"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, feat-prd2-2-auth]
candidate_id: "7cc2fd1f"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Anel de foco afastado em botão Flutter com strokeAlign maior que 1

## Contexto
O problema é a criação de um anel de foco em um botão Flutter, onde o anel deve estar colado na borda primária do botão, com um contraste adequado.

## Detalhes
- **Contraste**: O anel deve ter um contraste de pelo menos 1,2:1 com a superfície do botão.
- **Bordas**: Utilizar `BorderSide(width: 2, strokeAlign: 1 + 2*gap/width)` para desenhar o anel fora da borda do botão.
- **Testes**: Verificar se `strokeInset == -gap` e o contraste entre o anel e a superfície do botão é de pelo menos 3.

## Próximos passos
- Implementar a lógica para calcular o `strokeAlign`.
- Testar a implementação em diferentes temas (filled e tonal).
- Verificar o contraste entre o anel e a superfície do botão.

## Conexões
- [[Design de Interface com Agente]]
