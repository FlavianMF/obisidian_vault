---
title: "Update do pack Antigravity deixa localharness_external velho"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, dotfiles]
candidate_id: "f848d6c1"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Update do pack Antigravity deixa localharness_external velho

## Contexto
O pack Antigravity foi atualizado em ~/.traycer/host/providers/antigravity/linux-x64/<versão>, mas o link ~/.local/bin/localharness_external não foi refazido.

## Detalhes
- O agy_acp_server novo recebe o harness antigo via ANTIGRAVITY_HARNESS_PATH.
- O chat falha com 'ACP error -32603'.
- Para resolver, execute traycer/install_agy_wrapper.sh após cada update.
- Ao rodar agy_acp_server manualmente, é necessário usar --uid= vazio, caso contrário, ele morre com 'Group nobody not found'.

## Próximos passos
- Verificar se o script traycer/install_agy_wrapper.sh está corretamente configurado.
- Testar a execução de agy_acp_server com --uid= vazio para garantir que não haja problemas de grupo.

## Conexões
- [[Design de Interface com Agente]]
