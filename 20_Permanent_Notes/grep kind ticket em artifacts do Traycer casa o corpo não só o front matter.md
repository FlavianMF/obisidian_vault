---
title: "grep '^kind: ticket' em artifacts do Traycer casa o corpo, não só o front matter"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, epics]
candidate_id: "3493e962"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# grep '^kind: ticket' em artifacts do Traycer casa o corpo, não só o front matter

## Contexto
O comando `grep '^kind: ticket'` é frequentemente usado para contar o número de tickets em arquivos de artefatos do Traycer. No entanto, este comando pode errar quando um modelo ou exemplo no corpo do arquivo repete a linha de front matter.

## Detalhes
Quando se usa `grep '^kind: ticket'`, ele conta todas as linhas que começam com `kind: ticket`, incluindo aquelas presentes no corpo do arquivo. Isso pode levar a contagens incorretas, pois o conteúdo do corpo do arquivo é considerado parte do front matter.

Para obter uma contagem precisa, é necessário ler apenas o bloco entre os dois primeiros '---'. Isso garante que apenas as linhas de front matter sejam contadas, evitando erros causados por repetições no corpo do arquivo.

## Próximos passos
- Implementar um script que use `grep` para contar apenas as linhas de front matter.
- Testar o script em diferentes arquivos de artefatos do Traycer.
- Documentar o processo e compartilhar com a equipe.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
