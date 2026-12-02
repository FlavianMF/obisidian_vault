---
title: "Hook note-opened não vê caminho relativo após cd"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, obsidian_vault]
candidate_id: "87b29b72"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Hook note-opened não vê caminho relativo após cd

## Contexto
O hook `note-opened` em `second-brain-note-opened.sh` só reconhece caminhos absolutos, `~/`, e `$HOME/` para arquivos `.md` do vault. Quando se usa o comando `cd ~/obsidian_vault && cat "40_Projects/x.md"`, o hook não grava `.used`. Mesmo que a sessão esteja no diretório do vault ou em um repositório sem dica, não há `.injected`.

## Detalhes
- **Script**: `second-brain-note-opened.sh`
- **Tipo de problema**: Hook não reconhece caminhos relativos
- **Caminhos afetados**: Caminhos relativos após `cd`
- **Efeitos observados**: `.used` não é gravado, `.injected` ausente

## Próximos passos
- Provar o problema com entrada sintética
- Investigar como o hook lida com caminhos relativos
- Considerar alterações no script para suportar caminhos relativos

## Conexões
- [[Design de Interface com Agente]]
