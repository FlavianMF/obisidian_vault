---
title: "pptx com nome acentuado: unzip falha por NFD"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-residencia-cariri-projects-fierce-platypus-4b4176ff7fd5]
candidate_id: "78c27be6"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# pptx com nome acentuado: unzip falha por NFD

## Contexto
O problema ocorre quando se tenta descompactar arquivos `.pptx` que contêm nomes de arquivo com acentuação provenientes de OneDrive ou Mac. O nome do arquivo vem em formato Normalization Form Decomposed (NFD), o que causa falhas ao descompactar com o comando `unzip`.

## Detalhes
- **Caminho do arquivo**: Use o comando `ls dir/*sufixo.pptx` para listar o arquivo corretamente.
- **Cópia para o scratchpad**: Copie o caminho do arquivo para o scratchpad antes de descompactar.
- **Arquivos relacionados**:
  - Comentários modernos: `ppt/comments/modernComment_*.xml`
  - Autor: `ppt/authors.xml`
  - Slide ligado por `sldId`

## Próximos passos
1. Verificar se o arquivo está em NFD usando ferramentas como `file` ou `iconv`.
2. Converter o nome do arquivo para Normalization Form Canonical (NFC) antes de descompactar.
3. Testar a descompactação novamente após a conversão.

## Conexões
- [[Design de Interface com Agente]]
