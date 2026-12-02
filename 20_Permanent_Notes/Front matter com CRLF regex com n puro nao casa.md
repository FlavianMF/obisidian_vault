---
title: "Front matter com CRLF: regex com \\n puro nao casa"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, flv]
candidate_id: "f7326991"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Front matter com CRLF: regex com \n puro nao casa

# Front matter com CRLF: regex com \\n puro nao casa

## Contexto
O regex padrão para detectar front matter YAML usa `---\n...---`, mas falha em arquivos que usam CRLF (Windows-style line endings). Isso pode levar a problemas de formatação ou até mesmo levantar exceções.

## Detalhes
Quando o front matter é escrito com CRLF (`\r\n`), o regex `---\n...---` não reconhece corretamente, pois `\n` não captura o `\r`. Para resolver isso, é necessário usar um regex que aceite tanto `\n` quanto `\r\n`, como `---\r?\n...---`.

Além disso, ao editar o front matter, é importante evitar a utilização de `yaml.dump`, pois isso pode alterar o formato do arquivo. Em vez disso, é recomendável editar apenas a linha `status:` por fatias de texto.

## Próximos passos
- Verificar se o arquivo foi salvo com CRLF.
- Atualizar o regex para aceitar tanto `\n` quanto `\r\n`.
- Editar o front matter manualmente, evitando o uso de `yaml.dump`.

## Conexões
- [[Design de Interface com Agente]]
