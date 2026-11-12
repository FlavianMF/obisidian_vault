---
title: Medição de Tokens do Setup - Baseline Estático e Contexto Longo
type: concept
tags: [tokens, claude-code, traycer, baseline, cache, medicao]
created: 2026-11-12
provenance: dotfiles
project: dotfiles
seen_in: [dotfiles]
confidence: low
scope: global
verified: 2026-11-04 via transcripts de ~/.claude/projects (210 sessões, 9.319 chamadas); a causa do salto de baseline não foi determinada
---

# Medição de Tokens do Setup - Baseline Estático e Contexto Longo

Dois custos dominam o gasto de tokens do setup. O primeiro é o baseline estático, que o setup carrega antes de o usuário digitar. O segundo é o contexto longo, que o cache relê a cada chamada.

## Como medir

O medidor exato e gratuito é o campo `usage` dos transcripts em `~/.claude/projects`. A API `count_tokens` exige chave de API, e a variável `ANTHROPIC_API_KEY` estava vazia. Veja o método em [[Medir baseline de contexto pelos transcripts do Claude Code]]. A razão medida é de cerca de 2,85 caracteres por token.

## Números medidos (2026-10-06 a 2026-11-04)

- A primeira chamada de uma sessão com Traycer tem mediana de 87.174 tokens (77 sessões). Sem Traycer, a mediana é de 52.179 (14 sessões).
- O baseline estático responde por 47% dos tokens lidos do cache.
- As chamadas com contexto acima de 200 mil tokens somam 52% da leitura de cache. As de 100 a 200 mil somam 41%.
- A mediana do pico de contexto por sessão é de 171.727 tokens. Em 93 de 207 sessões, o pico passa de 200 mil.
- As definições de ferramentas ocupam cerca de 62% do baseline. A ferramenta `Artifact` sozinha pesa 36.869 caracteres. 13 das 38 ferramentas `traycer_a2a` não rodaram em 30 dias.
- O `Bash` devolveu 10,95 milhões de caracteres em 5.890 chamadas. É o maior volume entre as ferramentas.
- A lista de skills tinha 140 entradas e 28.920 caracteres. Os 13 agentes `ecc-*` aparecem na lista mesmo com o ECC desligado.

## Salto de baseline

A mediana subiu de 53 a 66 mil tokens (até 2026-10-23) para 81 mil (2026-10-26) e para 87 mil (novembro). Ninguém determinou a causa. Nenhum alarme avisou.

## Ações priorizadas

1. Adie ou remova as ferramentas do Traycer que quase ninguém usa. Ganho estimado: cerca de 20 mil tokens por chamada. A origem fica no host do Traycer, fora dos dotfiles.
2. Compacte ou limpe o contexto antes de 150 mil tokens.
3. Filtre a saída do `Bash` com um hook `PreToolUse`.
4. Corte as listas que entram em toda sessão (skills e agentes).
5. Meça por componente com `/context` e falhe o CI se o baseline subir mais de 5%.

## Consequência para a regra de 80 mil tokens

A primeira chamada de uma sessão já consome cerca de 85 mil tokens. Uma regra "pare em 80k" dispara antes do primeiro turno. Reescreva a regra como "tokens adicionados depois do baseline".

## Medição de 2026-11-12

O prefixo de um filho do Traycer é de cerca de 78 mil tokens. O do Claude Code puro é de 31,1 mil. Veja [[Traycer, claude -p ou Claude Code - Regra de Uso]].

## Fontes

- Artifact "Tokenizadores e economia de tokens no setup" (2026-11-04).
- Artifact "Estado: medição de tokens do setup (checkpoint)" (2026-11-04).
- Artifact "Traycer, claude -p ou Claude Code: regra de uso" (2026-11-12).

## Conexões

- [[Medir custo de settings com claude -p --settings e usage JSON]]
- [[Router de Tokens em 3 Camadas - Carga, Contexto e Modelo]]
- [[Roteamento de Modelo por Tipo de Tarefa - O Guia do Traycer é o Roteador]]
- [[Orquestração de Agentes e Custo de Tokens]]
