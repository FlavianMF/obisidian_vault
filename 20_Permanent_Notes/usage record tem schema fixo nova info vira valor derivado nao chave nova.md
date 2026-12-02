---
title: "usage record tem schema fixo: nova info vira valor derivado, nao chave nova"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, obsidian_vault]
candidate_id: "7f0576e9"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# usage record tem schema fixo: nova info vira valor derivado, nao chave nova

## Contexto
O sistema `valid_record` exige que o conjunto de chaves (`set(raw)`) seja igual a `RECORD_KEYS`, um conjunto fixo de 13 chaves. Adicionar uma nova chave inválida aos registros antigos resulta em sua exclusão, enquanto o registro é ignorado no relatório.

## Detalhes
- **Validação de Schema**: O sistema verifica se todas as chaves presentes em `raw` correspondem a `RECORD_KEYS`.
- **Inclusão de Chave Inválida**: Adicionar uma chave não listada em `RECORD_KEYS` resulta na exclusão do registro.
- **Relatório**: Registros com chaves inválidas são ignorados no relatório.
- **Categoria Inferida**: A categoria inferida do `gitBranch` do transcript é armazenada no campo `category`.

## Armadilhas
- **Exclusão de Registros**: Adicionar uma chave inválida exclui o registro, o que pode levar a perda de informações valiosas.
- **Ignorância de Registros**: Registros com chaves inválidas são ignorados no relatório, o que pode ocultar problemas.

## Próximos Passos
- Revisar a implementação de `valid_record` para garantir que não haja exclusão acidental de registros válidos.
- Implementar uma verificação adicional para detectar e reportar registros com chaves inválidas, em vez de ignorá-los.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
