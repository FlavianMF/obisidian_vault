---
title: "agy não expande ~ em skills.json"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-clever-badger-8f039df7bb39]
candidate_id: "e6340771"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# agy não expande ~ em skills.json

## Contexto
O Antigravity CLI utiliza um arquivo `skills.json` para definir habilidades personalizadas. No entanto, ao tentar usar caminhos relativos como `~/.agents/skills`, o log do agy exibe a mensagem "must be an absolute path". Isso ocorre porque o agy não expande automaticamente o til (~) para o caminho do diretório home.

## Detalhes
- **Projeto**: traycer-clever-badger-8f039df7bb39
- **Fonte**: agent

Para resolver este problema, é necessário renderizar o arquivo `skills.json` com o caminho expandido usando a variável de ambiente `$HOME`, em vez de linkar diretamente do repositório. Isso garante que o agy reconheça o caminho corretamente e carregue as habilidades personalizadas.

## Próximos passos
1. Modificar o script ou comando responsável por gerar o `skills.json` para expandir o caminho com `$HOME`.
2. Testar a configuração alterada para garantir que as habilidades personalizadas sejam carregadas corretamente.
3. Documentar a mudança para futuras referências e possíveis problemas relacionados.

## Conexões
- [[Design de Interface com Agente]]
