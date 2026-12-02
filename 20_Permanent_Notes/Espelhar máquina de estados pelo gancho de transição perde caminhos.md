---
title: "Espelhar máquina de estados pelo gancho de transição perde caminhos"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-mvp3]
candidate_id: "6e36140b"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Espelhar máquina de estados pelo gancho de transição perde caminhos

## Contexto
No flows-editor, o método `Runner._to` é o único chamador de `transition()`. No entanto, `_try_loop` volta a colocar o estado em `pending`, gravando o histórico diretamente. O método `start_run` salva o estado sem chamar `_save`, e um estado transitório como `failed` também não chega ao disco.

## Detalhes
- **Runner._to**: Chama `transition()` para mudar de estado.
- **_try_loop**: Volta a colocar o estado em `pending` e grava o histórico diretamente.
- **start_run**: Salva o estado sem chamar `_save`.
- **Estado transitório (failed)**: Não chega ao disco.

## Próximos passos
Para espelhar o estado em um artefato externo, reconcilie a partir do estado salvo depois de cada `save`, não no gancho da transição.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
