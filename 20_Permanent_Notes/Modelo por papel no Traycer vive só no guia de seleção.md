---
title: "Modelo por papel no Traycer vive só no guia de seleção"
type: decision
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [decision, traycer-dotfiles-cosmic-ocelot-adaf5d0bc664]
candidate_id: "dd60730f"
tier: "L3"
score: 0.9
provenance: sb-nightly-triage
confidence: low
---

# Modelo por papel no Traycer vive só no guia de seleção

## Contexto
O Traycer não tem uma configuração específica por papel. Para fixar um modelo para commit, é necessário editar o arquivo `traycer/agent-selection-guide.md` no repositório e executar o script `traycer/install_guide.sh`, que copia o conteúdo para `~/.traycer` com backup.

## Detalhes
- **Arquivo de configuração**: `traycer/agent-selection-guide.md`
- **Script de instalação**: `traycer/install_guide.sh`
- **Destino**: `~/.traycer`

## Próximos passos
- Verificar se o subagente git-ops do Claude Code é uma alternativa viável para a configuração por papel no Traycer.

## Conexões
- [[Design de Interface com Agente]]
