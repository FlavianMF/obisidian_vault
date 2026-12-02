---
title: "Teste de vazamento de segredo reprova o próprio scanner"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, feat-prd2-2-auth]
candidate_id: "0a0d1c27"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Teste de vazamento de segredo reprova o próprio scanner

## Contexto
O scanner de segredos procura por sentinelas específicas e verifica se os valores dos segredos atendem a certos padrões. No caso do SMTP_PASS, o scanner pode rejeitar valores que não correspondem ao padrão esperado.

## Detalhes
Quando o scanner de segredos procura por SMTP_PASS=[^$ ], ele espera que o valor do segredo não comece com um dolar (`$`). No entanto, se o valor do segredo é passado como uma string literal ou com aspas (`SMTP_PASS=\"$x\"`), o diff entre o valor esperado e o valor real pode falhar, causando o teste de segredo a reprovar.

Para evitar esse problema, é recomendável montar a sentinela por concatenação e escrever SMTP_PASS=$x sem aspas. Além disso, o segredo deve ser enviado no corpo da requisição usando o parâmetro `--data-binary @arquivo`, em vez de ser passado como argumento do comando `curl`.

## Próximos passos
- Verificar se a sentinela foi montada corretamente.
- Testar o envio do segredo no corpo da requisição usando `--data-binary @arquivo`.
- Re-executar o teste de segredos para garantir que o problema foi resolvido.

## Conexões
- [[Design de Interface com Agente]]
