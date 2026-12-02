---
title: "Test-NetConnection com origem 192.168.x indica Tailscale desligado no Windows"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-dotfiles-control-pc]
candidate_id: "12818291"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Test-NetConnection com origem 192.168.x indica Tailscale desligado no Windows

## Contexto
O problema ocorre quando se usa o comando `Test-NetConnection` em um sistema Windows e a origem do pacote é uma IP da LAN (192.168.x). Se a interface de rede for Wi-Fi, o pacote para uma IP na faixa 100.x não entra na tailnet.

## Detalhes
- **SourceAddress**: IP da LAN (192.168.x)
- **Interface**: Wi-Fi
- **Destino**: IP na faixa 100.x

Se o Tailscale estiver ativo, a origem do pacote deve ser um IP na faixa 100.x. É importante verificar o status do Tailscale usando o comando `tailscale status` antes de concluir que o broker está desligado.

## Próximos passos
1. Verifique o status do Tailscale com `tailscale status`.
2. Se o Tailscale estiver ativo, verifique se a IP de destino está corretamente configurada na tailnet.
3. Se o Tailscale estiver desligado, reinicie o serviço e verifique novamente.

## Conexões
- [[Design de Interface com Agente]]
