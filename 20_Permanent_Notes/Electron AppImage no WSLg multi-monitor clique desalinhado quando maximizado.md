---
title: "Electron AppImage no WSLg multi-monitor: clique desalinhado quando maximizado"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-spry-squid-97c1a72bcb40]
candidate_id: "0954a6ea"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Electron AppImage no WSLg multi-monitor: clique desalinhado quando maximizado

## Contexto
O problema ocorre com o Traycer rodando como AppImage em um ambiente WSLg (Windows Subsystem for Linux GUI) com múltiplos monitores. O clique em elementos da interface gráfica fica desalinhado quando a janela é maximizada.

## Detalhes
- **Software**: Traycer
- **Versão**: Não especificada
- **Ambiente**: Electron AppImage, WSLg, multi-monitor (3840x1080)
- **Configuração**: `ozone-platform=x11` no XWayland

## Armadilhas
- Hipótese de bug de offset multi-monitor do WSLg
- Possível solução: testar `--ozone-platform=wayland`
- Alternativa: usar apenas um monitor

## Próximos passos
- Confirmar se o problema persiste com `ozone-platform=wayland`
- Testar a aplicação em um ambiente sem múltiplos monitores
- Documentar o problema e reportar ao desenvolvedor do Traycer

## Conexões
- [[Design de Interface com Agente]]
