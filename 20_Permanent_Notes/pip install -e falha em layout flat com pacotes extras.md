---
title: "pip install -e falha em layout flat com pacotes extras"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-mvp3]
candidate_id: "5b0864f6"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# pip install -e falha em layout flat com pacotes extras

## Contexto
O projeto `traycer-mvp3` utiliza um layout flat para organizar pastas de dados (flows, skills, prompts, ui). Ao tentar realizar um install editable (`pip install -e .`), ocorre um erro relacionado a múltiplos pacotes de nível superior sendo descobertos.

## Detalhes
O erro é causado pela estrutura do projeto flat, onde setuptools não consegue determinar corretamente quais pacotes devem ser instalados. A solução sugerida é adicionar a configuração `include = ["engine*", "server*"]` no arquivo `pyproject.toml` para especificar quais pacotes devem ser incluídos.

Além disso, foi observado que o comando `make` pode apontar para um outro venv sem pytest. Para corrigir isso, é necessário passar o caminho do venv Python3 explicitamente, por exemplo: `PYTHON=.venv/bin/python`.

## Próximos passos
1. Adicionar a configuração `include = ["engine*", "server*"]` no arquivo `pyproject.toml`.
2. Verificar e corrigir o comando `make` para garantir que ele utilize o venv Python3 correto.

## Conexões
- [[Design de Interface com Agente]]
