---
title: "Observer propõe patches para worktrees e epics efêmeros do Traycer"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, obsidian_vault]
candidate_id: "b5ad87fd"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Observer propõe patches para worktrees e epics efêmeros do Traycer

## Contexto
O Observer propôs patches para gerar diffs (patches) em diferentes diretórios do Traycer, incluindo `.traycer/worktrees`, `.traycer/epics` e `/tmp`. A suíte de testes utiliza `/tmp` como raiz, o que levanta questões sobre a segurança e a confiabilidade dos patches.

## Detalhes
- **patches.propose**: Gera patches para as seguintes raízes: `.traycer/worktrees`, `.traycer/epics` e `/tmp`.
- **Filtro ephemeral_root**: Introduziu um filtro `ephemeral_root` em `patches.py` para evitar a geração de patches em diretórios efêmeros.
- **SB_PATCHES_ALLOW_TMP**: Configuração de ambiente que desativa o marcador `/tmp` no Fixture, permitindo a execução dos testes sem a inclusão de patches em `/tmp`.
- **mock.patch**: O módulo `mock.patch` não alcança subprocessos do CLI, limitando sua eficácia na geração de patches.

## Próximos passos
- Revisar a implementação do filtro `ephemeral_root` para garantir que ele funcione corretamente em todos os cenários.
- Explorar alternativas para o uso de `/tmp` como raiz, considerando a segurança e a confiabilidade dos patches.
- Atualizar a documentação para refletir as mudanças implementadas.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
