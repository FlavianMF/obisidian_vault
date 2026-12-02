---
title: "Regex de PII com quantificador aberto é quadrático"
type: concept
created: 2026-11-24
moc: "Design de Interface com Agente"
tags: [regex, pii, ui, performance]
source_inbox: "1cb6cdd9-regex-de-pii-com-quantificador-aberto-e-quadratico.md"
tier: "L3"
score: 0.677
provenance: sb-nightly-triage
confidence: low
---

# Regex de PII com quantificador aberto é quadrático

E-mail [\\p{L}...]+@ e telefone {6,} sem teto travam a UI em beforeSend com texto longo (base64, data URL).

# Regex de PII com quantificador aberto é quadrático

## Contexto
O problema descrito ocorre quando se usa expressões regulares (regex) para capturar dados pessoais identificáveis (PII) como e-mails e telefones. Especificamente, o uso de quantificadores abertos, como `{6,}` sem teto, pode levar a um comportamento quadrático em termos de desempenho.

## Detalhes
- **E-mail**: A regex `[\\p{L}...]+@` é usada para capturar e-mails. O uso de `...` como quantificador aberto pode levar a uma complexidade exponencial, especialmente com textos longos.
- **Telefone**: A regex `{6,}` sem teto pode causar problemas de desempenho significativos, especialmente quando o texto é muito longo.
- **Impacto**: Esses problemas afetam negativamente a performance da UI, especialmente em eventos como `beforeSend`, onde o texto pode ser codificado em base64 ou contiver URLs de dados.

## Próximos passos
1. **Validação de Regex**: Revisar e otimizar as regex usadas para capturar PII.
2. **Testes Performance**: Realizar testes com textos longos para verificar a performance das regex.
3. **Limitações**: Implementar limitações nos campos de entrada para evitar textos muito longos, como `local-part {1,64}`, `labels {1,63}`, e `telefone {6,30}`.
4. **Documentação**: Atualizar a documentação com informações sobre os problemas de desempenho e as medidas tomadas para mitigá-los.

## Conexões
- [[Design de Interface com Agente]]
