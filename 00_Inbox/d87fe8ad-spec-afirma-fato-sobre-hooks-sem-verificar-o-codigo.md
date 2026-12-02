---
title: Spec afirma fato sobre hooks sem verificar o código
type: trap
tags: [traycer-obisidian-google-keep, hooks, settings.json, transcripts]
created: 2026-11-09
summary: A spec dizia que nada escreve .opened e que nenhum transcript tem a mensagem de limite; ambos existiam. Antes de planejar, verifique cada fato com rg em hooks, settings.json e transcripts.
confidence: low
provenance: sb-nightly-triage
---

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
