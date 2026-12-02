---
title: Painel de Projetos
type: moc
tags: [moc, projects, dashboard]
created: 2026-11-20
provenance: manual
confidence: low
verified: 2026-11-20 via sb projects validate e checkouts locais
---

# Painel de Projetos

Visão consolidada dos projetos disponíveis para trabalho no workspace e dos cadastros no `sb projects` (`00_META/projects/manifest.yaml`).

## Ativos no `sb projects` (curados para trabalho)

### Prioridade P1

| Projeto | Nota | Fase | Checkout | Branch | Repo | Harness / Modelo | Próximo passo | Bloqueio |
|---|---|---|---|---|---|---|---|---|
| `outlet_promo` | [[outlet_promo]] | `execucao` | `/home/flv/outlet_promo` | `develop` | `https://github.com/FlavianMF/outlet_promo.git` | `claude` / `sonnet` (`high`) | Fechar entrega do MVP e deploy staging | — |
| `obsidian_vault` | [[obsidian_vault]] | `execucao` | `/home/flv/obsidian_vault` | `master` | `https://github.com/FlavianMF/obisidian_vault.git` | `claude` / `sonnet` (`high`) | Avançar PRD-004 e consolidar sb projects | — |
| `dotfiles` | [[dotfiles]] | `execucao` | `/home/flv/dotfiles` | `master` | `https://github.com/FlavianMF/dotfiles.git` | `claude` / `sonnet` (`high`) | Integrar PRs abertas (Herdr/Cockpit/install) | — |
| `secretario_projetos` | [[secretario_projetos]] | `planejamento` | `/home/flv/projetos_claude/secretario` | `master` | `local` | `claude` / `sonnet` (`high`) | Definir escopo do secretário separado do sb e do dotfiles | — |
| `herdr` | [[herdr]] | `execucao` | `/home/flv/herdr` | `master` | `local` | `claude` / `sonnet` (`high`) | Configurar setup do Herdr e sincronizar scripts/configs base | — |
| `hardr-project` | [[hardr-project]] | `execucao` | `/home/flv/hardr-project` | `master` | `local` | `claude` / `sonnet` (`high`) | Integrar o Herdr com outras ferramentas e projetos | — |

### Prioridade P2

| Projeto | Nota | Fase | Checkout | Branch | Repo | Harness / Modelo | Próximo passo | Bloqueio |
|---|---|---|---|---|---|---|---|---|
| `flows_editor` | [[flows_editor]] | `spec` | `/home/flv/projetos_claude/flows-editor` | `main` | `FlavianMF/flows-editor` | `claude` / `sonnet` (`high`) | Rodar server.jev_route_report em alguns dias e decidir se liga a aplicação do roteador Jev | — |
| `effortless` | [[effortless]] | `execucao` | `/home/flv/projetos_claude/effortless` | `main` | `https://github.com/FlavianMF/effortless.git` | `claude` / `sonnet` (`high`) | Estabilizar plugin agy e HUD | — |
| `jev-workflow` | [[jev-workflow]] | `execucao` | `/home/flv/projetos_claude/jev-workflow` | `main` | `https://github.com/FlavianMF/jev-workflow.git` | `claude` / `sonnet` (`high`) | Validar verbo router e calibrar hooks | — |
| `projetos_pesquisa` | [[projetos_pesquisa]] | `execucao` | `/home/flv/projetos_pesquisa` | `feat/pack-cnpj` | `local` | `claude` / `sonnet` (`high`) | Revisar dirty files e fechar pack-cnpj | — |

### Prioridade P3

| Projeto | Nota | Fase | Checkout | Branch | Repo | Harness / Modelo | Próximo passo | Bloqueio |
|---|---|---|---|---|---|---|---|---|
| `harness2` | [[harness2]] | `execucao` | `/home/flv/projetos_harness/harness2` | `feat/traycer-proposer-channel` | `https://github.com/google-research/harness2.git` | `claude` / `sonnet` (`high`) | Validar traycer-proposer-channel e round_refine | — |
| `llm-boost` | [[llm-boost]] | `revisao` | `/home/flv/projetos_llm_boost` | `main` | `https://github.com/FlavianMF/llm-boost.git` | `claude` / `sonnet` (`high`) | Testar perfil Lenovo LOQ 83UX e integrar ao fluxo | — |
| `projetos_router` | [[projetos_router]] | `execucao` | `/home/flv/projetos_router` | `master` | `local` | `claude` / `sonnet` (`high`) | Integrar voice-router ao second-brain e flows | — |

## Ativos fora do `sb` (protegidos pela `jev-denylist`)

- [[correcoes_docs_tcc]] — `status: active` · `/home/flv/projetos_pnaat/correcoes_docs_tcc` (`master`) · fora do `manifest.yaml` (`pnaat` / `cariri` na denylist).
- [[Direcao_Tese_e_Carreira]] — `status: active` · `/home/flv/projetos_ita` (`master`) · fora do `manifest.yaml` (`mestrado` / `projetos_ita` na denylist).

## Concluídos e arquivados (`40_Projects/`)

- [[birthday_counter - Engenharia e Arquitetura]] — `status: completed`
- [[Palestra_SE_Business]] — `status: completed`
- [[hermes_docker]] — `status: archived`
- [[hermes_validator]] — `status: archived`
- [[ollama-8gb-configs]] — `status: archived` (substituído por [[llm-boost]])
- [[MB-249 - Guia de Estudo]] — `status: archived`

## Visão dinâmica (Obsidian Dataview)

```dataview
TABLE
  status AS "Status",
  prioridade AS "Pri",
  fase AS "Fase",
  proximo_passo AS "Próximo Passo",
  bloqueio AS "Bloqueio"
FROM "40_Projects"
WHERE type = "project" AND status = "active"
SORT prioridade ASC, file.name ASC
```
