---
title: Headroom Preserva o Prefixo do Cache e Comprime Só o Turno Recente
type: concept
tags: [headroom, proxy, cache, anthropic, compressao, tokens]
created: 2026-11-12
provenance: dotfiles
project: dotfiles
seen_in: [dotfiles, flows_editor]
confidence: low
scope: global
verified: 2026-11-12 via leitura do código do Headroom (artifact de arquitetura) e do dashboard /stats (19:10 UTC)
---

# Headroom Preserva o Prefixo do Cache e Comprime Só o Turno Recente

O Headroom é um proxy HTTP entre o agente e o provedor. Ele protege o prefixo do cache e comprime só o turno recente. Por isso a compressão quase não age, e o cache do provedor paga a economia.

## A invariante de preservação do prefixo

- A zona congelada (*Frozen Prefix Zone*) guarda o prompt de sistema, as ferramentas e as mensagens com `cache_control`. O proxy as mantém intactas, bit a bit.
- A zona viva (*Live Zone*) é o turno de execução recente. Só ela sofre compressão.
- O motor em Rust corta e emenda bytes direto no JSON bruto, sem reserializar. Assim o hash do prefixo não muda.

## Salvaguardas que protegem o cache

- Os cabeçalhos beta (`anthropic-beta`, `openai-beta`) fazem parte da chave do cache. Se o agente largar um deles entre turnos, o provedor invalida o prefixo. O proxy guarda a união dos cabeçalhos por sessão e os reenvia.
- O proxy emite `cache_control` automático só no modo de pagamento por uso. Ele evita interferir na assinatura digital do cliente em assinatura.
- A política de falha é abrir a passagem (*fail-open*). Se a compressão passar de 15 s ou lançar exceção, o proxy encaminha os bytes originais.
- O alarme `proxy_passthrough_bytes_modified_total` conta toda requisição de passagem direta cujos bytes mudaram. Esse contador denuncia veneno de cache.

## O que os números mostram (2026-11-12)

| Indicador | Valor |
|---|---|
| Compressão do headroom | 0,48% dos tokens |
| Economia da compressão | US$ 1,82 (7,9% do custo) |
| Acerto do cache da Anthropic | 98,1% |
| Economia do cache | cerca de US$ 190 |

O cache vale cerca de 100 vezes mais que a compressão. Não ligue o Headroom esperando uma queda grande de custo. Ligue para medir, e use-o como proxy persistente que não quebra o prefixo.

## Conexões

- [[Custo de Cache ao Trocar de Modelo - Política do Jev]]
- [[Traycer, claude -p ou Claude Code - Regra de Uso]]
- [[Traycer Remove Variáveis AGY_ACP_ Antes de Iniciar o Processo]]
- [[Orquestração de Agentes e Custo de Tokens]]

## Fontes

- Artifact "Headroom Architecture Deep-Dive" (2026-11-12): invariante do prefixo, cabeçalhos beta e política de falha.
- Artifact "Traycer, claude -p ou Claude Code: regra de uso" (2026-11-12): números do dashboard.
