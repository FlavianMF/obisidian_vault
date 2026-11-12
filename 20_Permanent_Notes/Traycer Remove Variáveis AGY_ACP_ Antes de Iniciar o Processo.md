---
title: Traycer Remove Variáveis AGY_ACP_ Antes de Iniciar o Processo
type: trap
tags: [traycer, antigravity, headroom, ccpa, wrapper, variaveis-de-ambiente]
created: 2026-11-12
provenance: dotfiles
project: dotfiles
seen_in: [dotfiles]
confidence: low
scope: global
verified: 2026-11-12 via artifact da correção (commit fef3a20 em dotfiles) e log do proxy; sessão nova do Antigravity ainda não verificada
---

# Traycer Remove Variáveis AGY_ACP_ Antes de Iniciar o Processo

O Traycer remove do ambiente toda variável com prefixo `AGY_ACP_` antes de iniciar o `agy_acp_server`. Uma variável com esse prefixo nunca chega ao processo do Antigravity.

## Sintoma

- `AGY_ACP_CCPA_BASE_URL` nunca chegava ao `agy_acp_server`.
- O tráfego CCPA do Antigravity ia direto para a nuvem do Google.
- O Headroom não via essas sessões. Elas não apareciam no dashboard.

## Causa

O prefixo `AGY_ACP_` pertence ao próprio Traycer. O host limpa as variáveis com esse prefixo antes de iniciar o processo. Definir a variável no env global ou no `envOverrides` não basta.

## Correção

O wrapper restaura a variável depois da limpeza do Traycer:

- `traycer/agy-acp-wrapper` recria `AGY_ACP_CCPA_BASE_URL` a partir de `GOOGLE_GEMINI_BASE_URL` (ou `HEADROOM_URL`) e só então chama o binário real.
- `traycer/setup_headroom.sh` grava a variável no env global e no `envOverrides` do Antigravity.
- O mesmo script reinstala o wrapper com `traycer/install_agy_wrapper.sh`, que está versionado.

Regra geral: se o Traycer remove uma variável, não a defina no ambiente de fora. Reponha-a dentro de um wrapper que roda depois da limpeza.
## Verificação

- Validado: no log do proxy, `fetchAvailableModels` respondeu `200`.
- Não verificado: uma sessão nova do Antigravity ainda não apareceu no dashboard depois do commit.
- Sessões abertas antes da correção mantêm o ambiente antigo. Abra uma sessão nova para testar.
- Se a sessão não aparecer em `http://127.0.0.1:8787/dashboard`, leia `~/.local/state/headroom/proxy.log`.

## Fonte

Artifact "Headroom: roteamento CCPA do Antigravity" (2026-11-12).

## Conexões

- [[Headroom Preserva o Prefixo do Cache e Comprime Só o Turno Recente]]
- [[Orquestração de Agentes e Custo de Tokens]]
