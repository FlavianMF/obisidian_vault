---
title: "Teste de contrato de flags com --help do binário real"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, traycer-dotfiles-rugged-falcon-8ca598960d3e]
candidate_id: "47b37996"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# Teste de contrato de flags com --help do binário real

## Contexto
O projeto `traycer-dotfiles-rugged-falcon-8ca598960d3e` requer testes rigorosos para garantir a integridade das flags do binário real. Os testes atuais usam um binário falso no PATH, mas não confere todas as flags passadas.

## Detalhes
O objetivo é criar um teste adicional que rode o binário real com a flag `--help` e verifique se todas as flags passadas estão presentes. Esse teste será especialmente útil para detectar mudanças nas flags do binário real, como as recentes alterações em `-ngl`, `--fit`, e `--jinja`.

## Próximos passos
1. Implementar o teste adicional que rode o binário real com `--help`.
2. Verificar se todas as flags passadas estão presentes no output do binário real.
3. Integração do novo teste nos scripts de teste existentes.
4. Executar os testes para garantir que o novo contrato está sendo seguido corretamente.

## Conexões
- [[Design de Interface com Agente]]
