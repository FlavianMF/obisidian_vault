---
title: Roteamento de Modelo por Tipo de Tarefa - O Guia do Traycer é o Roteador
type: decision
tags: [roteamento, traycer, jev, modelos, llama-cpp, esforco]
created: 2026-11-12
provenance: dotfiles
project: dotfiles
seen_in: [dotfiles, flows_editor]
confidence: low
scope: global
verified: 2026-11-12 via artifact de status do Jev (1262 testes passando, hook em dry run); as correções P0 de 2026-11-04 não foram conferidas no dotfiles
---

# Roteamento de Modelo por Tipo de Tarefa - O Guia do Traycer é o Roteador

O guia de seleção do Traycer decide harness, modelo e esforço por papel e por risco. Ele reage à cota. Não crie um segundo roteador abaixo dele.

## Decisão de arquitetura (2026-11-04)

- Não adote o subagente `triage` do GOAT dentro do Claude Code. Ele duplicaria as regras do Traycer.
- Implemente só as camadas que faltam: esforço fixo, portão de verificação, registro de custo e registro de escaladas.
- CCR, LiteLLM e `projetos_router` ficam fora de escopo. Eles exigem cobrança por API ou OpenRouter.
- Na assinatura, a unidade real é a janela de cota, não o dólar. O roteamento economiza janela de 5 h e evita bloqueio.

## Quatro camadas

1. **Guia do Traycer:** tabela de papéis, gatilhos para Opus, limites do Flash e guarda de cota.
2. **Sessão do agente:** roda no modelo e esforço que o Traycer passou.
3. **Subagentes nativos:** o modelo vem do frontmatter. O esforço quase nunca está fixo.
4. **Hooks:** portão e registro. O portão do Stop existia desligado em todos os projetos.

## O Jev troca o modelo por tipo de tarefa

- O Traycer troca o modelo de um agente vivo com `traycer agent configure`. O servidor chama o CLI por subprocess.
- A rota `POST /traycer/agents/{id}/route` roda em dry run por padrão.
- `local` mapeia para `opencode` com `llamacpp:coder7b` e esforço `None`. Essa é a decisão do usuário em 2026-11-12.
- Só os tipos `broad_search`, `mechanical` e `general` vão para `local`. O resto volta ao Claude.
- Se o `/health` do llama-server falhar, o fallback vai para o Claude.
- O hook só registra. Ele nunca aplica a troca. O Jev classifica prompt curto de forma instável: uma pergunta virou `mechanical`.
- Antes de ligar a aplicação, rode `python3 -m server.jev_route_report` e leia o relatório. Depois ative o modo ativo só para `claude`.

## Defeitos achados em 2026-11-04

- O guia instalado mandava `git` para `llamacpp:coder7b`, e esse modelo não existia em `opencode.json`. A rota só funcionava pelo fallback `haiku`.
- A cópia instalada em `~/.traycer/` divergia do repo. O `install_guide.sh` copia do repo e apagaria as edições.
- `modelSettings` não tinha `claude-opus-5-5`. Um `/model opus` manual caía no `effortLevel: xhigh` global. Veja [[CLAUDE_CODE_EFFORT_LEVEL anula effort de subagentes]].
- A regra "passe `model` explícito para julgamento de Opus" anula o frontmatter do agente, porque o parâmetro por invocação tem precedência.

## Correções P0 propostas

1. Copie o guia para `dotfiles/traycer/` e acerte a rota `git`.
2. Fixe `effortLevel` em `medium` e adicione `claude-opus-5-5: high` em `modelSettings`.
3. Reescreva a regra de `model` explícito no `CLAUDE.md`.
4. Ligue `CLAUDE_FORMAT_TYPECHECK=1` num projeto web. Nunca use `idf.py` no portão.

Em 2026-11-04 nenhum arquivo de configuração tinha mudado. Confira o estado atual antes de agir.

## Fontes

- Artifact "Roteamento de modelos no nosso setup" (2026-11-04) e "Handoff: aplicar roteamento de modelos no setup" (2026-11-04).
- Artifact "Status: roteador Jev no Traycer (2026-11-12)".

## Conexões

- [[Local Primeiro no Traycer - Roteamento de Agentes para llama.cpp com Escalonamento]]
- [[Custo de Cache ao Trocar de Modelo - Política do Jev]]
- [[Hook de Projeto Não Carrega nos Chats do Traycer - Só o Hook Global]]
- [[Router de Tokens em 3 Camadas - Carga, Contexto e Modelo]]
- [[Orquestração de Agentes e Custo de Tokens]]
