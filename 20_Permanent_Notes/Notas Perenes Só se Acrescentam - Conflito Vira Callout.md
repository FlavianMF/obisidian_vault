---
title: Notas Perenes Só se Acrescentam - Conflito Vira Callout
type: pattern
tags: [vault, governanca, permanent-notes, agentes, imutabilidade]
created: 2026-11-12
provenance: obsidian_vault
project: obsidian_vault
seen_in: [obsidian_vault]
confidence: low
scope: global
verified: 2026-11-12 via CLAUDE.md do vault (regras 1 a 9) e estudo de 2026-11-10; o fluxo noturno de organização não foi exercitado de ponta a ponta
---

# Notas Perenes Só se Acrescentam - Conflito Vira Callout

Uma nota em `20_Permanent_Notes/` nunca se reescreve. O agente só acrescenta ao fim. Nada se apaga.

## Por que

Nenhum processo em segundo plano pode reescrever uma nota perene sem comando explícito. Uma reescrita invisível apaga a prova do que se sabia antes. Esse princípio de não-intrusão sustenta as regras abaixo.

## Regras

- **Enriquecer:** anexe ao fim da nota uma seção `### [AAAA-MM-DD] Atualização` com o fato novo e a fonte.
- **Conflito de fatos:** o agente não decide sozinho. Ele insere, antes da seção afetada, um callout `> [!WARNING] Conflito de Fatos Detectado em AAAA-MM-DD`. O callout traz a premissa existente, a nova evidência e a proposta de resolução.
- **Conflito em várias notas:** grave `outputs/relatorios/AAAA-MM-DD-conflito-<assunto>.md` e avise o usuário.
- **Nota obsoleta:** marque `status: superseded` e crie a nota nova com `supersedes`. O estudo propunha uma tag `#obsoleto`, mas a regra do vault vence.
- **Apagar:** `rm`, truncar arquivo e remover registro são proibidos fora de `outputs/`. Essa é a única pasta volátil.
- **Inbox:** nunca apague nem edite a captura. Troque só `- [ ]` por `- [x]`.

## Fronteiras do agente

- `00_META/manifests/` é gerado pelo `sb`. Ninguém o toca.
- `index.md` é um catálogo gerado e cobre só `20_Permanent_Notes/`. Depois de criar ou enriquecer uma nota perene, rode `atualizar_index.py`.
- Os arquivos `<hash>-<slug>.md` em `00_Inbox/` são candidatos do `sb`. O usuário os tria em `/review-web`. O agente de organização processa só `00_Inbox/inbox.md`.
- Escreva de forma atômica: grave num arquivo temporário e troque com `os.replace`. O Obsidian nunca lê um buffer pela metade.
- Cada sessão de organização anexa uma linha de auditoria ao `log.md`: `## [AAAA-MM-DD HH:MM] organizacao | <resumo>`.

## Fontes

- Artifact "Estudo: Atualização de Notas Permanentes" (2026-11-10): princípio, salvaguardas e fluxo.
- Artifact "Plano de Implementação: Segundo Cérebro com Catálogo e Roteamento por Conhecimento" (2026-11-10): fatos verificados no cofre.

## Conexões

- [[Documentação Desatualizada é Bug, Não Dívida]]
- [[Second Brain - Ondas de Performance, FinOps e Triagem Noturna]]
- [[Orquestração de Agentes e Custo de Tokens]]
