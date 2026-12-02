---
title: "Perfil de skills por papel só em worktree dedicado do agente filho"
type: concept
created: 2026-11-13
moc: "Design de Interface com Agente"
tags: [skills-auto-router, agent, worktree]
source_inbox: "3c5aee0c-perfil-de-skills-por-papel-so-em-worktree-dedicado-do-agente.md"
tier: "L3"
score: 0.693
provenance: sb-nightly-triage
confidence: low
---

# Perfil de skills por papel só em worktree dedicado do agente filho

O orquestrador grava skillOverrides, enabledPlugins e o orçamento da lista no settings.local.json do worktree do filho antes do traycer_create_agent. Recuse o checkout principal e o próprio diretório do chamador. O orçamento faz a economia, e o papel escolhe quais descrições sobrevivem.

# Perfil de skills por papel só em worktree dedicado do agente filho

## Contexto
O objetivo é criar um perfil de habilidades específico para cada papel, utilizando um worktree dedicado do agente filho. Isso envolve o orquestrador gravando `skillOverrides`, `enabledPlugins` e o orçamento da lista no `settings.local.json` do worktree do filho antes do `traycer_create_agent`. O checkout principal e o próprio diretório do chamador são recusados.

## Detalhes
- **Orquestrador**: Grava `skillOverrides`, `enabledPlugins` e o orçamento da lista no `settings.local.json` do worktree do filho.
- **Recusa de checkout**: Recusa o checkout principal e o próprio diretório do chamador.
- **Orçamento**: Realiza a economia, determinando quais descrições sobrevivem.

## Próximos passos
- Implementar a gravação dos dados no `settings.local.json`.
- Implementar a lógica para recusar o checkout principal e o próprio diretório do chamador.
- Testar a implementação para garantir que o orçamento funcione corretamente.

## Conexões
- [[Design de Interface com Agente]]
