---
title: "make flow-test usa python3 do PATH"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-stellar-beaver-475de3cf1b9e]
candidate_id: "ea7de2e9"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# make flow-test usa python3 do PATH

## Contexto
O comando `make flow-test` pode falhar se o Python 3 no PATH estiver apontando para um ambiente virtual (venv) de outro projeto que não tenha o pytest instalado.

## Detalhes
Quando o venv do PATH não tiver o pytest instalado, o comando `make flow-test` pode falhar. Para evitar isso, é recomendado rodar o comando com a variável de ambiente `PYTHON` definida para o Python 3 do sistema (`/usr/bin/python3`).

## Próximos passos
- Verificar se o pytest está instalado no venv atual.
- Se não estiver, instalar o pytest no venv atual.
- Rode o comando `make flow-test` com a variável de ambiente `PYTHON` definida para `/usr/bin/python3`.
- Testar novamente o comando `make flow-test`.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
