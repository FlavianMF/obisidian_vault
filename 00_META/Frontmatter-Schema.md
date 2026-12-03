---
title: Frontmatter Schema
type: meta
tags: [meta, agentic-ai, knowledge-base, schema]
created: 2026-08-09
provenance: manual
---

# 🧬 Frontmatter Schema

Esta nota é a fonte canônica do schema de frontmatter usado por todas as notas
deste vault. `generate_manifests.py` e `backfill_frontmatter.py` (skill
`second-brain-sync`) leem e escrevem exatamente estes campos — se você editar
este schema, atualize os dois scripts junto.

## 🏛️ Campos

| campo | obrigatório | notas |
|---|---|---|
| `title` | sim | legível por humano, pode diferir do nome do arquivo |
| `type` | sim | `meta, pattern, decision, concept, trap, project, literature, moc, inbox, template, unclassified`; também em uso no vault: `article` e `literature-note` (fichas em `10_Literature_Notes/References/`) e `permanent` (notas-conceito de tecnologia em `20_Permanent_Notes/`) |
| `tags` | sim | lista, pode ser `[]` |
| `created` | sim | `YYYY-MM-DD` |
| `provenance` | recomendado | `manual` para notas escritas à mão; nome do projeto de origem para notas destiladas por agente; `unknown` quando a origem não é recuperável (nem pelo `git log`, nem por `project:`) |
| `project` | opcional | texto livre, já usado ad hoc em notas de projeto |
| `verified` | opcional | `AAAA-MM-DD via <como foi checado>` (ex.: `2026-09-11 via git log`). **Recomendado em toda nota que afirma estado de um sistema** — versão, status de proposta, contagem, "já implementado"/"pendente". Torna a idade da afirmação visível em vez de invisível; sem ele, a obsolescência só aparece quando alguém se queima. Ver [[Documentação Desatualizada é Bug, Não Dívida]] |
| `confidence` | opcional | `low` (visto uma vez, não reproduzido; **toda nota nova nasce `low`, escrita por agente ou à mão**, o `vault_sync.py` recusa o contrário), `medium` (reproduzido ou documentado upstream), `high` (confirmado em 2+ projetos, por teste, ou por 2+ sessões de leitura em telemetria). Subir o nível numa nota existente exige evidência verificada pelo `vault_sync.py`: `medium` pede `verified:` atualizado; `high` pede 2+ projetos em `seen_in`, `verified:` novo citando teste, ou 2+ leituras em `.opened`/`.used`. Descer não exige nada |
| `seen_in` | opcional | lista de projetos que confirmaram a nota, ex.: `[capella_mcp, orbita-platform]`. Confirmar nota existente = acrescentar aqui, não criar nota duplicada |
| `scope` | opcional | `global` (padrão) ou `project`. Nota `project` não é candidata a promoção |
| `status` | opcional | `active` (padrão quando ausente), `superseded`, `completed` (projetos) ou `archived` (projetos e notas permanentes aposentadas pelo `sb garden`). Notas `superseded` e `archived` continuam no vault e nos manifests, mas ficam fora de `search_fts` ativo; o `sb doctor` avisa quando nenhuma nota declara `supersedes` para uma `superseded` |
| `supersedes` | opcional | título ou wikilink da nota que esta substitui (ou lista deles), ex.: `supersedes: [[Título Antigo]]`. O `sb doctor` acusa erro se o alvo não existir. Substituir = nota nova com `supersedes` + nota antiga com `status: superseded`; não apague a antiga |
| `fase` | opcional | fase atual do projeto (ex.: `spec`, `planejamento`, `execucao`, `revisao`). Específico para `type: project` |
| `prioridade` | opcional | prioridade no painel: `P1`, `P2` ou `P3`. O `sb doctor` rejeita qualquer outro valor. Específico para `type: project` |
| `proximo_passo` | opcional | próxima ação executável do projeto (máx. 200 caracteres, validado pelo `sb doctor`). Específico para `type: project` |
| `bloqueio` | opcional | impedimento ou dependência pendente (máx. 200 caracteres, validado pelo `sb doctor`). Vazio/ausente se desbloqueado. Específico para `type: project` |
| `traycer_task` | opcional | identificador ou slug da task/epic no Traycer para correlação com agentes. Específico para `type: project` |

`path` nunca é campo de frontmatter — é metadado computado, só existe nos
manifests (`00_META/manifests/`).

`generate_manifests.py` busca os campos por nome (`data.get(...)`), então todo campo
opcional ausente vira coluna vazia. `confidence` e `seen_in` viram colunas dos manifests
(e `seen_in` alimenta o `session_hint.sh`); a data no início de `verified` alimenta
`--stale-report`. `scope` é só lido por agente. Campos opcionais de projeto (`fase`, `prioridade`, `proximo_passo`, `bloqueio`, `traycer_task`) são consumidos pelo `sb projects` e validados pelo `sb doctor`, mas não viram colunas nos manifests.

**Promoção:** a promoção de `confidence` (`low` -> `medium` -> `high`) acontece de forma autônoma e determinística em `sb consolidate` e `sb garden` a partir de `seen_in`, `verified:` com teste e telemetria `.opened`/`.used`.

## 🔍 Como `type` é inferido no backfill

Para notas sem frontmatter (`backfill_frontmatter.py`), `type` é derivado da
pasta:

| pasta | `type` |
|---|---|
| `20_Permanent_Notes/` | `concept` |
| `90_Assets/` | `template` |
| `30_MOCs/` | `moc` |
| `40_Projects/` | `project` |
| `00_Inbox/` | `inbox` |
| `10_Literature_Notes/` | `literature` |
| `00_META/` | `meta` |
| arquivo com nome `Skill - *.md` | `pattern` (independe da pasta) |
| qualquer outra | `unclassified` |

O backfill nunca sobrescreve um campo já preenchido — só completa o que falta.

## 🔗 Conexões
- [[Skill - Sincronização de Conhecimento Recursiva]]
- [[00_META/Agent-Instruction]]
