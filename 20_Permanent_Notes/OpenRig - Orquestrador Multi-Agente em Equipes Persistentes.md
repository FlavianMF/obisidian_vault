---
title: OpenRig - Orquestrador Multi-Agente em Equipes Persistentes
type: concept
tags: [agentic-ai, orchestration, openrig, multi-agent, tmux, mcp, sqlite, tooling]
created: 2026-11-24
provenance: flows-editor
seen_in: [flows-editor]
verified: 2026-11-24 via openrig.dev, mvschwarz/openrig e pesquisa web (nao executado localmente)
confidence: low
---

# OpenRig - Orquestrador Multi-Agente em Equipes Persistentes

**OpenRig** (`openrig.dev`, repositório `mvschwarz/openrig`, licença Apache 2.0) é um orquestrador e runtime multi-agente local escrito em TypeScript por Mike Schwarz. O projeto se define como *"Docker Compose for coding agents"* e coordena harnesses como Claude Code, Codex e Pi em equipes persistentes.

## Conceitos centrais

O OpenRig separa o executor individual da camada de equipe:

- **Harness vs. Rig:** um harness envolve um modelo e suas ferramentas, enquanto um **rig** envolve múltiplos harnesses em uma equipe coordenada.
- **Pods:** agrupamentos lógicos de agentes dentro de um rig (ex.: `product`, `dev`, `qa`).
- **Seats:** instâncias persistentes dentro de um pod, com endereço estável (ex.: `dev-owner@first-project`, `dev-build@starter`, `orch-lead@workshop`).
- **Edges:** canais direcionados entre seats ou pods (`delegates_to`, `can_observe`, `collaborates_with`, `escalates_to`).
- **Continuidade:** snapshots de estado (`rig down --snapshot`) e filas duráveis restauram a equipe por nome após quedas ou reinicializações.

## Especificações declarativas (`RigSpec` e `AgentSpec`)

O usuário declara a topologia e os membros do rig em YAML:

- **`RigSpec`:** define pods, seats, tipos de arestas permitidos e políticas de continuidade ou escalonamento.
- **`AgentSpec`:** define parâmetros do modelo, harness de partida, arquivos de contexto e permissões operacionais por seat (`floor`, `full_bypass` ou `inherit`).

## Arquitetura e pacotes

A pilha local do OpenRig roda na máquina do desenvolvedor em quatro peças principais:

- **Daemon (`@openrig/daemon`):** servidor HTTP em **Hono** com API REST, streams WebSocket, migrações SQLite, serviços de domínio e runtime adapters para executar binários sem modificá-los.
- **Persistência e sessões (SQLite + `tmux`):** o SQLite armazena estado, metadados, filas de trabalho e histórico de handoffs. Cada agente roda dentro de uma sessão `tmux` gerenciada e anexável.
- **Workflow runtime (`workflow-runtime.ts`):** módulo em `packages/daemon/src/domain/workflow-runtime.ts` que liga especificações declarativas a pacotes duráveis de fila, trilhas de passos, fronteiras de dependência e portões de aprovação humana.
- **Servidor MCP embutido:** expõe ferramentas como `rig_up`, `rig_ps` e `rig_send` para que agentes (como o líder) inspecionem a topologia, criem seats e deleguem tarefas em tempo de execução.
- **CLI e TUI (`@openrig/cli`, `@openrig/tui`):** mais de 30 subcomandos no CLI (`rig up`, `rig down --snapshot`, `rig ps`, `rig send`, `rig broadcast`, `rig chatroom`, `rig queue`, `rig grow`, `rig expand`, `rig shrink`, `rig launch`, `rig remove`, `rig adopt`, `rig bind`, `rig attach`, `rig seat status`, `rig seat set-permissions`, `rig seat continue`) e uma TUI com grafo de topologia, tabela e inspeção de seat (`--follow canvas`). Interfaces web antigas ficam em manutenção.

## Afinidade e diferenças frente a `flows-editor` e `Herdr`

Os três projetos ocupam camadas adjacentes da orquestração local de agentes:

- **`flows-editor` (governança de pipeline SDLC):** usa DAG em YAML (`flows/ecc-dev.yaml`), filhos efêmeros a frio por fase via `AgentAdapter`, prova de sucesso por `mtime` e tamanho de arquivo em disco, travas de cota (`> 80%`) e roteamento FinOps/Jev. O OpenRig mantém seats duráveis em `tmux` com filas SQLite e auto-delegação por MCP.
- **Afinidade com `flows-editor`:** ambos separam o orquestrador dos harnesses por adaptadores, declaram dependências em YAML, misturam modelos por função, aplicam portões humanos e recuperam estado localmente sem nuvem.
- **`Herdr` (`hc` / `herdr-core` + `herdr-app`):** atua no substrato de terminais persistentes que o OpenRig hoje resolve com `tmux`, com reporte de estado por OSC 7501 (`idle`, `working`, `done`, `blocked`, `error`), mensagens pai-filho (`<hc from="...">`), paridade SSH/WSL (`--on <machine>`) e janelas gerenciadas pelo `herdr-app`.
- **Composição possível:** um `AgentAdapter` do `flows-editor` pode acionar o OpenRig ou o `hc` no lugar do `traycer`, e o OpenRig pode usar o `hc` como backend de sessão no lugar do `tmux`.

## O que NÃO funcionou e ressalvas

Nenhuma ferramenta do OpenRig foi instalada, configurada ou executada localmente nesta pesquisa. Toda a nota resume fontes públicas (`openrig.dev`, `mvschwarz/openrig` e referências indexadas em 2026-11-24). Por isso o nível segue como `confidence: low`.

## 🔗 Conexões

- [[Orquestração de Agentes e Custo de Tokens]]
- [[Traycer - Workspace de Agentes em Worktrees Paralelas]]
- [[Model Context Protocol (MCP)]]
- [[opencode]]
- [[claude-code]]
