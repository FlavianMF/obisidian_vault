---
title: "Spec afirma fato sobre hooks sem verificar o codigo"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-obisidian-google-keep]
candidate_id: "d87fe8ad"
tier: "L3"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Spec afirma fato sobre hooks sem verificar o codigo

# Spec afirma fato sobre hooks sem verificar o código

## Contexto
A spec relatava que não há nenhuma escrita `.opened` e que nenhum transcript contém a mensagem de limite. No entanto, foi descoberto que ambos os fatos eram falsos.

## Detalhes
- **Fato 1**: A spec afirma que não há escrita `.opened`.
  - Verificação em `hooks`: Falso.
- **Fato 2**: A spec afirma que nenhum transcript contém a mensagem de limite.
  - Verificação em `transcripts`: Falso.

## Armadilhas
- **Armadilha 1**: Não verificar corretamente os fatos antes de planejar.
- **Armadilha 2**: Relyar apenas na spec sem validar com os dados reais.

## Próximos passos
- Verificar cada fato com rigor em `hooks`, `settings.json` e `transcripts`.
- Atualizar a spec com as informações corretas.

## Conexões
- [[Design de Interface com Agente]]
