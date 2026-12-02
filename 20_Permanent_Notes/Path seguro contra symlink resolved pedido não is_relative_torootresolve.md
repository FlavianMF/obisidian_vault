---
title: "Path seguro contra symlink: resolved == pedido, não is_relative_to(root.resolve())"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-stellar-beaver-475de3cf1b9e]
candidate_id: "c7a3bf0e"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Path seguro contra symlink: resolved == pedido, não is_relative_to(root.resolve())

## Contexto
O problema descrito é uma armadilha relacionada à segurança de caminhos em sistemas que lidam com symlinks. Os symlinks podem ser usados para acessar arquivos ou diretórios fora do escopo esperado, o que pode levar a vulnerabilidades de segurança.

## Detalhes
Para evitar symlinks perigosos, é recomendado verificar se o caminho resolvido é igual ao caminho pedido. Isso pode ser feito calculando `candidate = base.resolve()/partes` e verificando se `candidate.resolve() == candidate`. Se ocorrer um `OSError` ou `RuntimeError`, essas exceções devem ser capturadas e convertidas em um código de erro 404.

No leitor, é importante verificar se o caminho é um symlink usando `is_symlink()` antes de seguir os links simbólicos.

## Próximos passos
1. Implementar a verificação `candidate.resolve() == candidate` para garantir que não há symlinks perigosos.
2. Capturar exceções `OSError` e `RuntimeError` e convertê-las em um código de erro 404.
3. Verificar se o caminho é um symlink usando `is_symlink()` no leitor.

## Conexões
- [[Design de Interface com Agente]]
