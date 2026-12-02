---
title: "Claude Code — Reuso de Contexto Sem Reescrita de Cache Frio"
type: pattern
tags:
  - claude-code
  - prompt-caching
  - tokens
  - handoff
created: 2026-11-18
provenance: dotfiles
seen_in:
  - dotfiles
verified: "2026-11-18 via inspeção de claude/settings.json, zsh/ecc-auto.zsh, effortless v1.72.0 e agents/AGENTS.md"
confidence: low
scope: global
---

## Resumo

Retomar uma sessão antiga e fria com `claude --continue` força uma reescrita completa do cache (`1.25x` do custo de input em vez de `0.1x` de leitura) no primeiro turno após o TTL expirar (`5m` ou `1h` de inatividade). Para reaproveitar contexto antigo sem pagar pela reescrita do transcript bruto, gere ou extraia um resumo enxuto para uma sessão nova.

## Por que o cache reescreve no `claude --continue`

1. **Expiração de TTL:** o cache de prompt da Anthropic expira após `5m` ou `1h` sem leitura/escrita (`effortless` assume `1h` por padrão). Quando expira, a primeira requisição após `--continue` reescreve todo o prefixo (system prompt, schemas de tools/MCPs, regras e histórico).
2. **Invalidação de prefixo (mesmo dentro de `< 1h`):**
   - Mudanças em plugins/skills/regras entre sessões (ex.: `zsh/ecc-auto.zsh` executando `ecc-project.sh`, `plugins-project.sh` e `skills-project.sh` antes de abrir o `claude`).
   - Troca de alias de system prompt (`claude-dev`, `claude-review`, `claude-research` via `--append-system-prompt-file`).
   - Troca de modelo ou mudança de esforço em modelos não `cacheSafe` (segundo `effortless/hooks/register.tsx`, `sonnet-5-5` e `opus-5-5` preservam cache ao mudar esforço; modelos antigos ou troca de modelo forçam reescrita).
3. **Hooks de `SessionStart`:** hooks sem `matcher` (ou com `resume`) como `second-brain-session-start.sh`, `ecc-session-start.sh` e `ste80` reinjetam contexto no fim da retomada; não invalidam o prefixo antigo se ele ainda estiver quente, mas adicionam tokens extras na retomada.

## Como reutilizar contexto antigo em uma sessão nova

1. **Handoff do `effortless` (antes de fechar ou ao esfriar):** usar o botão **Handoff** na barra do `effortless` (**Quick** para resumo curto em sessão limpa, ou **Full** para gravar `HANDOFF.md` com estado do git). Na próxima sessão nova, abrir apontando para `HANDOFF.md`.
2. **Busca pontual com `memex` (sessão já fechada):** em uma sessão nova limpa, rodar `memex --no-update-check --non-interactive search "<termos>"` para puxar apenas trechos/decisões relevantes sem carregar o transcript inteiro.
3. **Resumo avulso barato:** sumarizar o transcript JSONL da sessão antiga com um modelo barato/local (`claude --model haiku -p ...` ou `llm-ask`) para gerar `HANDOFF.md` antes de abrir a sessão principal.
4. **Estado persistente entre sessões:** registrar próximo passo em `sb projects update <slug> --proximo-passo "..."` e tarefas abertas no `todo` (Herdr).
5. **Fallback se já abriu com `--continue`:** rodar `/compact <foco>` imediatamente (no setup `dotfiles`, `effortless` configura `compactWith: "haiku"` e `fast-jev-compaction` está ativo), embora a compactação ainda leia o transcript antigo uma vez.

## O que NÃO funcionou

- Usar `claude --continue` em sessões antigas (`> 1h`) e pesadas para perguntas novas: além de pagar `1.25x` de cache write em todo o histórico antigo, a sessão já recomeça perto do limite da janela de contexto.
- Esperar que `SessionStart` ou troca de modelo economize tokens ao retomar: trocar de modelo (ou de flags `--append-system-prompt-file` / plugins habilitados) quebra o prefixo do cache mesmo antes do TTL expirar.
