---
title: "os.walk(followlinks=False) ainda segue symlink de arquivo"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-stellar-beaver-475de3cf1b9e]
candidate_id: "1f9a4042"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# os.walk(followlinks=False) ainda segue symlink de arquivo

## Contexto
O comando `os.walk` em Python é usado para percorrer diretórios de forma recursiva. O parâmetro `followlinks=False` é suposto garantir que symlinks não sejam seguidos durante a descida em pastas, mas isso não é o caso para symlinks de arquivo.

## Detalhes
- **followlinks=False**: Barra a descida em pastas symlink, mas não impede que symlinks de arquivo apareçam em `filenames`.
- **read_bytes**: Lê o conteúdo do alvo do symlink de arquivo, não do symlink em si.
- **Path.is_dir()**: Segue symlinks, retornando `True` para symlinks de pasta.
- **is_relative_to(root)**: Não funciona corretamente com symlinks de pasta raiz, pois `root` vem de `resolve()`.

## Armadilhas
- Usar `followlinks=False` não garante que symlinks de arquivo sejam ignorados.
- Symlinks de pasta podem ser confundidos com pastas reais.
- `is_relative_to(root)` pode retornar `False` para symlinks de pasta raiz.

## Próximos passos
- Verificar explicitamente se o caminho é um symlink usando `Path.is_symlink()`.
- Tratar symlinks de arquivo como arquivos normais.
- Usar `Path.resolve()` com cuidado ao verificar relações de caminho.

## Conexões
- [[Design de Interface com Agente]]
