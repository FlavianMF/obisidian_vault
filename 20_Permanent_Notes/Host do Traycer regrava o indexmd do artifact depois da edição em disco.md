---
title: "Host do Traycer regrava o index.md do artifact depois da edição em disco"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, epics]
candidate_id: "cc86e786"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Host do Traycer regrava o index.md do artifact depois da edição em disco

## Contexto
O host do Traycer reordena as chaves e adiciona o campo `assignee` ao front matter dos artifacts localizados em `~/.traycer/epics`.

## Detalhes
Ao editar o front matter de um artifact, é crucial localizar a chave dentro do bloco de front matter, nunca pelo número da linha. O host do Traycer pode reordenar as chaves e adicionar o campo `assignee`, o que pode levar a conflitos ou perda de informações.

## Próximos passos
1. Releia o front matter do artifact após a edição.
2. Compare o conteúdo atualizado com a versão original.
3. Se necessário, corrija as chaves e remova o campo `assignee` adicionado pelo host.
4. Salve as alterações corretamente.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
