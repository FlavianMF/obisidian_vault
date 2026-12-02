---
title: "Escritor de front matter: trocar só a linha status dentro do bloco"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-stellar-beaver-475de3cf1b9e]
candidate_id: "d94e734f"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Escritor de front matter: trocar só a linha status dentro do bloco

## Contexto
Em artifacts do Traycer, o host regrava index.md e reordena chaves. É necessário trocar a linha `status` por regex dentro do trecho entre os dois `---`, usando bytes (sem traduzir CRLF), temporariamente com nome iniciado em ponto, preservando o modo, comparando o valor e releitura dos bytes antes de usar `os.replace`. Nunca deve ser usado `yaml.dump`.

## Detalhes
- **Arquivo**: index.md
- **Bloco YAML**: Entre os dois `---`
- **Linha a trocar**: `status`
- **Método**: Usar regex para substituição
- **Bytes**: Sem tradução de CRLF
- **Nome temporário**: Iniciado em ponto
- **Preservação do modo**: Manter o modo original do arquivo
- **Comparação**: Comparar o valor antes da substituição
- **Releitura de bytes**: Antes de usar `os.replace`
- **Proibido**: Usar `yaml.dump`

## Próximos passos
1. Identificar a localização exata do bloco YAML entre os dois `---`.
2. Ler o conteúdo do arquivo em bytes.
3. Aplicar a regex para substituir a linha `status`.
4. Comparar o valor antes da substituição.
5. Releitura dos bytes antes de usar `os.replace`.
6. Salvar as alterações, mantendo o modo original do arquivo.

## Conexões
- [[Design de Interface com Agente]]
