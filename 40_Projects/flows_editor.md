---
title: flows_editor
type: project
tags: [project]
created: 2026-11-12
status: active
confidence: low
prioridade: P2
fase: spec
proximo_passo: Rodar server.jev_route_report em alguns dias e decidir se liga a aplicação do roteador Jev
bloqueio: 
---

# flows_editor

Ferramenta para criar e rodar fluxos de automação com agentes de código (motor em `engine/`, filhos do Traycer por fase, portões humanos). O repo guarda o roteador Jev, o proxy Headroom e a política de cache. O épico Traycer deste projeto virou as notas abaixo (2026-11-12).

## Conhecimento do épico

- [[Custo de Cache ao Trocar de Modelo - Política do Jev]]: o custo do cache entra na decisão de trocar de modelo.
- [[Headroom Preserva o Prefixo do Cache e Comprime Só o Turno Recente]]: o Headroom protege o prefixo e comprime só o turno recente.
- [[Hook de Projeto Não Carrega nos Chats do Traycer - Só o Hook Global]]: o hook do roteador Jev precisa viver no `settings.json` global.
- [[Roteamento de Modelo por Tipo de Tarefa - O Guia do Traycer é o Roteador]]: não crie um segundo roteador abaixo do guia do Traycer.
- [[Traycer, claude -p ou Claude Code - Regra de Uso]]: regra de escolha entre os três harnesses.
- [[Medição de Tokens do Setup - Baseline Estático e Contexto Longo]]: como medir o custo de tokens do setup.
- [[Orquestração de Agentes e Custo de Tokens]]: MOC do tema.

## Docs no repo

`docs/arquitetura.md`, `docs/decisoes.md`, `docs/headroom.md` e `docs/jev-router.md`.
