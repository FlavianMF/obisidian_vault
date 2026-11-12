---
title: Traycer, claude -p ou Claude Code - Regra de Uso
type: decision
tags: [traycer, claude-code, claude-p, headroom, custo, tokens]
created: 2026-11-12
provenance: flows_editor
project: flows_editor
seen_in: [flows_editor]
confidence: low
scope: global
verified: 2026-11-12 via dashboard do headroom (/stats, 19:10 UTC) e prefixos medidos; os limites da regra ainda não foram validados com uma semana de dados
---

# Traycer, claude -p ou Claude Code - Regra de Uso

Comece pela ferramenta mais leve que cobre a necessidade. Suba só quando a tarefa pedir algo que ela não tem.

## Custo fixo por chat

| Ferramenta | Prefixo por chat | Estado |
|---|---|---|
| Filho no Traycer | cerca de 78 mil tokens | medido (77.684, 81.136 e 81.799) |
| Claude Code puro (`claude -p "/context"`) | 31,1 mil tokens | medido |
| `claude -p` headless do flows-editor | cerca de 9,8 mil tokens | medido, com MCPs, skills e comandos desligados |

A diferença entre o Traycer e o Claude Code puro é de cerca de 47 mil tokens. Ela vem de 38 ferramentas `traycer_a2a`, 2 do navegador, skills e texto de sistema. Ninguém separou o peso de cada parte.

## Regra

| Use | Quando | Exemplos |
|---|---|---|
| Traycer | Há 2 ou mais agentes em paralelo, outro harness (`antigravity`, `opencode`, `codex`), troca de modelo de um agente, handoff por artifact ou um flow do flows-editor. | Implementação com testes em paralelo, revisão por outro modelo, trabalho local com llama.cpp. |
| `claude -p` headless | O trabalho é um passo só, sem conversa, com resultado checável. | Commit, abrir PR, formatar, ler e resumir arquivos. |
| Claude Code puro | A conversa tem um só dono, no mesmo repositório, sem orquestração. | Depurar um bug, explorar código, mudança pequena com iteração. |

## O que só o Traycer entrega

- Agentes em paralelo, cada um com seu modelo e esforço.
- Troca de modelo em agente vivo, com `traycer agent configure`. Um hook do Claude Code puro não troca o modelo da sessão.
- Outros pools de cota: `antigravity` e o llama.cpp local (via `opencode`, 0 de cota).
- Handoff por artifact e um worktree por agente.

## Regras de apoio

- Troque de chat antes de 100 mil tokens. Escreva um spec de handoff e continue em um chat novo.
- Se a semana do plano Pro passar de 80%, mande o trabalho mecânico para `antigravity` ou para o llama.cpp local.
- Defina `JEV_CACHE_TTL_S=3600` no hook do Jev. Veja [[Custo de Cache ao Trocar de Modelo - Política do Jev]].

## Dados do dashboard (2026-11-12)

- 717 de 2.914 requisições carregam tokens. Entrada total de 104,1 milhões, cerca de 145 mil por requisição.
- O custo com headroom foi de US$ 21,11, contra US$ 22,93 sem ele. O cache da Anthropic acertou 98,1% e economizou cerca de US$ 190. Veja [[Headroom Preserva o Prefixo do Cache e Comprime Só o Turno Recente]].
- O Traycer pesa até 32% da entrada (47 mil sobre 145 mil). É um teto, porque supõe que toda requisição vem de um chat do Traycer.
- Cota do plano Pro: 66% na janela de 5 h e 78% na semana. A cota é a restrição real.
- Não existe interruptor por agente para os MCPs `traycer_a2a` e `traycer-browser`. O host os injeta com `alwaysLoad`. O dado vem de código minificado, sem teste com um filho real.
- O proxy não registra chat nem agente. O custo por chat do Traycer ainda é estimativa.

## Riscos do claude -p headless

- A regra do `Co-Authored-By` pode não valer, porque `--setting-sources project` pula as configurações do usuário. Veja [[Commits e PRs sem Co-Authored-By do Claude]].
- O comando `gh pr create` não foi testado nesse modo.
- O filho headless vive em memória e não recupera processo órfão.
- Hooks e plugins do usuário ficam desligados dentro do filho. Veja também [[claude -p headless bloqueia escrita em claude mesmo com acceptEdits]].

## Como validar

- Marque o chat de cada requisição no headroom.
- Colete uma semana de dados e compare o custo por tarefa nas três ferramentas.
- Revise os limites da regra com esses números. O artifact não inventou limites de custo.

## Fonte

Artifact "Traycer, claude -p ou Claude Code: regra de uso" (2026-11-12).

## Conexões

- [[Medir custo de settings com claude -p --settings e usage JSON]]
- [[Medição de Tokens do Setup - Baseline Estático e Contexto Longo]]
- [[Orquestração de Agentes e Custo de Tokens]]
