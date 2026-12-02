---
title: "rsync -a falha com chgrp em dir que container re-chowna"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-dotfiles-control-pc]
candidate_id: "9a689557"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# rsync -a falha com chgrp em dir que container re-chowna

## Contexto
O problema ocorre quando se tenta sincronizar um volume de container (ex.: `mosquitto/data`) usando `rsync -a` em uma VPS, onde o dono do diretório é alterado pelo container. Isso resulta em erros ao sincronizar com permissão insuficiente.

## Detalhes
- **Erro**: rsync -a sem root dá erro 23.
- **Solução**: Use `rsync -rlpt --no-owner --no-group`.
- **Exclusão**: Exclude sem barra inicial (config/*) casa também subpastas como mosquitto/config/*; ancore com /config/*.

## Próximos passos
1. Verificar se a solução funciona em todos os casos.
2. Documentar o problema e a solução em um arquivo README do projeto `traycer-dotfiles-control-pc`.
3. Testar a sincronização em diferentes ambientes para garantir consistência.

## Conexões
- [[Design de Interface com Agente]]
