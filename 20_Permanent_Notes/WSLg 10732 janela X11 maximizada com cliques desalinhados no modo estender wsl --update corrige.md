---
title: "WSLg 1.0.73.2: janela X11 maximizada com cliques desalinhados no modo estender; wsl --update corrige"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-spry-squid-97c1a72bcb40]
candidate_id: "cac6c16b"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# WSLg 1.0.73.2: janela X11 maximizada com cliques desalinhados no modo estender; wsl --update corrige

## Contexto
O problema ocorreu com a versão 1.0.73.2 do WSLg, onde janelas X11 maximizadas apresentavam cliques desalinhados no modo estender com dois monitores. O Electron em ozone x11 era o aplicativo afetado.

## Detalhes
- **Versão do WSLg**: 1.0.73.2
- **Sintoma**: Clique desalinhado só maximizado, 2 monitores estendidos.
- **Aplicativos envolvidos**: Electron em ozone x11
- **Arquivo de log**: weston.log
- **Resolução**: wsl --update (kernel 6.18.33.2 para 6.18.54.1)

## Próximos passos
- Verificar se a resolução persiste após a atualização.
- Testar o problema em outras versões do WSLg.
- Documentar o comportamento no modo duplicar para comparação.

## Conexões
- [[Design de Interface com Agente]]
