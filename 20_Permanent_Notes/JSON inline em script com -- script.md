---
title: "JSON inline em script com <!-- <script>"
type: concept
created: 2026-11-13
moc: "Design de Interface com Agente"
tags: [web, security, javascript]
source_inbox: "e9a15e1e-json-inline-em-script-com-script.md"
tier: "L3"
score: 0.893
provenance: sb-nightly-triage
confidence: low
---

# JSON inline em script com <!-- <script>

Escapar só </script em <script type=application/json> não basta: '<!-- <script>' põe o tokenizador HTML em double escaped, e o </script> real não fecha a tag. Troque todo < por \\u003c no JSON.

# JSON inline em script com <!-- <script>

## Contexto
O problema ocorre quando se tenta inserir um JSON dentro de uma tag `<script>` em HTML, utilizando o tipo `application/json`. Se o JSON contém a sequência `</script>`, o tokenizador HTML pode interpretá-la como o fechamento da tag `<script>`, o que resulta em um erro.

## Detalhes
Quando se tem o seguinte código:
```html
<script type="application/json">
{
  "message": "</script>"
}
</script>
```
O tokenizador HTML interpreta `</script>` como o fechamento da tag `<script>`, o que resulta em um erro de sintaxe.

## Próximos passos
Para evitar este problema, é necessário escapar todas as ocorrências de `<` no JSON. A solução é substituir todos os `<` por `\u003c`. Por exemplo:
```html
<script type="application/json">
{
  "message": "\\u003c/script>"
}
</script>
```
Dessa forma, o JSON será corretamente interpretado pelo navegador sem causar erros de sintaxe.

## Conexões
- [[Design de Interface com Agente]]
