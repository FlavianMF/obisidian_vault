---
title: Custo de Cache ao Trocar de Modelo - Política do Jev
type: decision
tags: [jev, cache, anthropic, traycer, roteamento, finops]
created: 2026-11-12
provenance: flows_editor
project: flows_editor
seen_in: [flows_editor]
confidence: low
scope: global
verified: 2026-11-12 via artifacts do épico Traycer (F0 a F4 commitadas em feat/jev-cache-routing, sem merge); F5 pendente
---

# Custo de Cache ao Trocar de Modelo - Política do Jev

O roteador Jev decide harness, modelo e esforço de um agente vivo. Antes desta política, ele ignorava o custo do cache. Agora o custo do cache entra na decisão de trocar de modelo.

## Regras do cache que governam a decisão

- A leitura de cache custa cerca de 0,1x do preço de entrada. A escrita custa cerca de 1,25x.
- O cache é por modelo. Um prefixo escrito no Opus não serve ao Sonnet nem ao Haiku.
- Trocar de harness (`antigravity`, `codex`) tira o turno do cache da Anthropic.
- O cache expira com o TTL. Nas escritas medidas, 98,6% usam TTL de 1 h.
- Mudar o esforço pode invalidar o cache do histórico. Esse efeito vem da documentação da Anthropic. Ninguém o mediu aqui.

## Política

Seja `H` o histórico em tokens. A troca só vale quando as três condições abaixo se cumprem:

1. O harness novo é igual ao atual.
2. O tempo ocioso é menor que o TTL.
3. O custo de trocar (`1.25 * H * preço do modelo novo`) é menor que o de ficar (`0.1 * H * preço do modelo atual`). Ou `H` é menor que `H_MAX`.

Se o tempo ocioso passar do TTL, o cache já expirou. Nesse caso a troca não tem penalidade, e o roteador escolhe por qualidade e preço.

Exemplo: trocar de Opus para Haiku com 100 mil tokens de histórico custa cerca de 125 mil tokens. Se o turno seguinte for curto, a troca não compensa. Com 1.000 tokens, a rota troca. Com 100.000, a rota fica e devolve `reason: "cache"`.

## Configuração

- `JEV_CACHE_TTL_S`: o padrão é 300. Defina 3600, porque o TTL medido é 1 h. Com 300, o Jev trocaria o modelo sobre um cache ainda quente.
- `JEV_CACHE_H_MAX`: o padrão é 20000.
- `JEV_PRICE_<MODELO>`: o padrão é 1.0 e não foi medido. Leia os preços da tabela do proxy.

## Agrupar etapas do fluxo

- Etapas com o mesmo modelo e o mesmo esforço podem dividir um chat. O histórico se reaproveita.
- Etapas que só precisam do diff (`commit`, `pr`) usam um chat novo e pequeno.
- A etapa `review` continua a frio. A independência do revisor vale mais que o cache.
- Um gate humano que dure mais que o TTL anula o ganho do agrupamento. Meça antes de agrupar `plan` com `implement`.

## Estado e limites

- As fases F0 a F4 e o simulador da UI estão implementados e commitados. A F5 (comparar com runs reais do `ecc-dev`) está pendente.
- O ganho esperado é pequeno. O cache já cobre 96,3% da entrada e os intervalos entre requests são de 3 a 7 s. A política só economiza em trocas de modelo com histórico grande.
- Falta um run ponta a ponta do `ecc-dev.yaml` completo.
- O histórico do proxy não guarda o id do chat nem do nó. O relatório não mede o custo de escrita por nó.

## Fontes

- Artifact "Jev router com cache: agrupar etapas do fluxo" (2026-11-12): política, fases F0 a F5 e números do cache.
- Artifact "Traycer, claude -p ou Claude Code: regra de uso" (2026-11-12): TTL medido de 1 h e `JEV_CACHE_TTL_S=3600`.

## Conexões

- [[Headroom Preserva o Prefixo do Cache e Comprime Só o Turno Recente]]
- [[Roteamento de Modelo por Tipo de Tarefa - O Guia do Traycer é o Roteador]]
- [[Traycer, claude -p ou Claude Code - Regra de Uso]]
- [[Router de Tokens em 3 Camadas - Carga, Contexto e Modelo]]
- [[jev-workflow]]
- [[Orquestração de Agentes e Custo de Tokens]]
