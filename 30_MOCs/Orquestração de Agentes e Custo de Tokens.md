---
title: Orquestração de Agentes e Custo de Tokens
type: moc
tags: [moc, traycer, claude-code, tokens, cache, roteamento, headroom]
created: 2026-11-12
provenance: flows_editor
---

# 🧭 Orquestração de Agentes e Custo de Tokens (MOC)

Mapa do que o vault sabe sobre **escolher a ferramenta, o modelo e o cache** ao orquestrar agentes. O mapa nasceu do épico Traycer de 2026-11. A lista é estática. O Obsidian renderiza este mapa sem Dataview.

## 🧭 Comece por aqui

- [[Traycer, claude -p ou Claude Code - Regra de Uso]] — quando usar cada ferramenta e quanto cada prefixo custa.
- [[Roteamento de Modelo por Tipo de Tarefa - O Guia do Traycer é o Roteador]] — quem decide harness, modelo e esforço.
- [[Custo de Cache ao Trocar de Modelo - Política do Jev]] — quando a troca de modelo compensa a reescrita do cache.

## 🔌 Proxy e cache

- [[Headroom Preserva o Prefixo do Cache e Comprime Só o Turno Recente]] — o cache paga a economia, não a compressão.
- [[Traycer Remove Variáveis AGY_ACP_ Antes de Iniciar o Processo]] — por que o Antigravity não passava pelo proxy.

## 🪝 Traycer na prática

- [[Hook de Projeto Não Carrega nos Chats do Traycer - Só o Hook Global]] — onde registrar um hook.
- [[Traycer - Workspace de Agentes em Worktrees Paralelas]]
- [[Harness2 flows transporte Traycer compartilhado]]
- [[Traycer - Arquitetura Multi-Host e Sincronizacao Remota Headless (VPS)]]
- [[Local Primeiro no Traycer - Roteamento de Agentes para llama.cpp com Escalonamento]]
- [[claude -p headless bloqueia escrita em claude mesmo com acceptEdits]]
- [[CLAUDE_CODE_EFFORT_LEVEL anula effort de subagentes]]

## 📏 Medição de tokens

- [[Medição de Tokens do Setup - Baseline Estático e Contexto Longo]] — onde o setup gasta tokens.
- [[Medir baseline de contexto pelos transcripts do Claude Code]]
- [[Medir custo de settings com claude -p --settings e usage JSON]]
- [[Router de Tokens em 3 Camadas - Carga, Contexto e Modelo]]

## 🧠 Second brain

- [[Second Brain - Ondas de Performance, FinOps e Triagem Noturna]] — as quatro ondas e o estado de cada uma.
- [[Notas Perenes Só se Acrescentam - Conflito Vira Callout]] — a regra de escrita do vault.

## 🔀 Orquestradores e arquiteturas externas

- [[OpenRig - Orquestrador Multi-Agente em Equipes Persistentes]] — runtime multi-agente local com `RigSpec`, seats em `tmux`, filas SQLite e MCP.
