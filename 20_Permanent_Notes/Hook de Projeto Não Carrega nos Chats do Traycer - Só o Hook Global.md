---
title: Hook de Projeto Não Carrega nos Chats do Traycer - Só o Hook Global
type: trap
tags: [traycer, hooks, claude-code, settings, jev]
created: 2026-11-12
provenance: flows_editor
project: flows_editor
seen_in: [flows_editor]
confidence: low
scope: global
verified: 2026-11-12 via log do hook em chats novos (campos agent_id e chat_model gravados); testado só com o hook do Jev
---

# Hook de Projeto Não Carrega nos Chats do Traycer - Só o Hook Global

Um hook em `.claude/settings.local.json` não carrega nos chats do Traycer. Só o hook de `~/dotfiles/claude/settings.json` carrega.

## O que aconteceu

- O hook do roteador Jev estava no `.claude/settings.local.json` do projeto. Nenhum chat do Traycer o executou.
- Ao mover o hook para o `settings.json` global, ele passou a rodar. Os chats novos gravaram `agent_id` e `chat_model` em `~/.local/state/second-brain/jev-route-hook.jsonl`.

## Como aplicar

- Registre qualquer hook que deva rodar em chats do Traycer no `settings.json` global.
- Não confie no `settings.local.json` do projeto para esse caso.
- Se o hook global apontar para um worktree por `FLOWS_EDITOR_HOME`, remova esse prefixo depois do merge. Senão o hook continua a ler código do worktree.
- Se o hook for novo, abra um chat novo para testar. Chats antigos mantêm a configuração anterior.

## Limite desta nota

O teste cobriu só o hook do Jev. Ninguém verificou se a regra vale para outros tipos de hook. Quando você descobrir outro caso, acrescente uma Atualização.

## Fonte

Artifact "Status: roteador Jev no Traycer (2026-11-12)".

## Conexões

- [[Roteamento de Modelo por Tipo de Tarefa - O Guia do Traycer é o Roteador]]
- [[Traycer - Workspace de Agentes em Worktrees Paralelas]]
- [[Orquestração de Agentes e Custo de Tokens]]
