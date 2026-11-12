---
title: Second Brain - Ondas de Performance, FinOps e Triagem Noturna
type: decision
tags: [second-brain, sb, performance, finops, fts5, triagem, hebbian]
created: 2026-11-12
provenance: obsidian_vault
project: second_brain_memory
seen_in: [obsidian_vault, projetos_router]
confidence: low
scope: global
verified: 2026-11-12 via leitura do código (vault_index.py, test_search_fts.py, session_hint.sh, sb.py, sb-nightly-triage); a Onda 4 não aparece no código
---

# Second Brain - Ondas de Performance, FinOps e Triagem Noturna

O plano "Second Brain — Performance, FinOps e Triagem Noturna" divide o trabalho em quatro ondas. Cada onda tem um agente e um spec de handoff.

## Onda 1: custo de contexto e arranque do CLI

- **Agente 1, FinOps de contexto.** A telemetria mostrou que injetar 5 notas no `SessionStart` custa 2.000 a 4.000 tokens por sessão, com taxa de leitura real perto de 0%. O hook agora emite um hint de 1 linha (menos de 25 tokens) e manda consultar com `sb search <termo>`. A opção `--full` mantém as 5 notas.
- **Agente 2, imports preguiçosos.** O `sb.py` importava módulos pesados a cada chamada. Cada subcomando agora importa só o que usa. Isso corta centenas de milissegundos em hooks frequentes como `sb status`.

## Onda 2: busca

O `sb search` passa a usar um índice SQLite FTS5 com ranking BM25, em `00_META/manifests/index.sqlite`. Se o banco não existir, a busca cai para o `vault_rank.sh`. A meta de latência é menor que 5 ms.

## Onda 3: triagem noturna

O `sb-nightly-triage` (em `~/dotfiles/bin`) processa a fila de candidatos sem supervisão. A inferência roda 100% offline, na GPU local (RTX 5050 de 8 GB), com `llm-batch`.

- Antes do lote, ele roda `pc-ctl power-mode llm-boost --ttl 2h`.
- Ao fim, ou em erro, ele restaura `pc-ctl power-mode balanced`.
- O modelo escreve rascunhos com `confidence: low`. Quem promove o rascunho a nota é o usuário, na revisão.

## Onda 4: arestas ponderadas

A especificação de `note_edges` cria um grafo ponderado em SQLite. O peso de cada aresta fica entre 0 e 1. Ele sobe com a co-utilização em tarefas (reforço hebbiano) e cai com o tempo (decaimento).

## Estado verificado em 2026-11-12

| Onda | Estado |
|---|---|
| 1 e 2 | Presentes no código. O commit `073ae38` entregou imports preguiçosos, hint JIT e FTS5, com testes. |
| 3 | O executável `sb-nightly-triage` existe em `~/dotfiles/bin`. Não rodei um lote. |
| 4 | Nenhum script menciona `note_edges`. Trate como não implementada. |

## Fontes

- Artifact "Second Brain — Performance, FinOps e Triagem Noturna" (2026-11-11): plano e handoffs das ondas 1 a 4.
- Artifact "Plano de Implementação: Segundo Cérebro com Catálogo e Roteamento por Conhecimento" (2026-11-10): `00_META/manifests/` é gerado pelo `sb` e ninguém o toca. O `index.md` cobre só `20_Permanent_Notes/`.

## Conexões

- [[Notas Perenes Só se Acrescentam - Conflito Vira Callout]]
- [[Medição de Tokens do Setup - Baseline Estático e Contexto Longo]]
- [[Router de Tokens em 3 Camadas - Carga, Contexto e Modelo]]
- [[Orquestração de Agentes e Custo de Tokens]]
