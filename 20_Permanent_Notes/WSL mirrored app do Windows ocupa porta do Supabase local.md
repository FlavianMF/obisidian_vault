---
title: "WSL mirrored: app do Windows ocupa porta do Supabase local"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-cosmic-wombat-0e033100fc43]
candidate_id: "ab478e0b"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# WSL mirrored: app do Windows ocupa porta do Supabase local

## Contexto
No modo de rede `mirrored` do WSL, a faixa dinâmica do Windows (49152-65535) cobre as portas 54321-54327. Um socket CLOSE_WAIT do Zoom.exe na porta 54324 causou o falha no start do Supabase com o erro 'address already in use'.

## Detalhes
- **Portas afetadas**: 54321-54327
- **Aplicativo**: Zoom.exe
- **Erro**: `address already in use`
- **Comando para identificar**: `netstat.exe -ano`

## Próximos passos
1. Fechar o aplicativo Zoom.exe.
2. Mover a faixa dinâmica de portas do Windows (usando `netsh int ipv4 set dynamicport`).
3. Tentar iniciar o Supabase novamente.

## Conexões
- [[Design de Interface com Agente]]
