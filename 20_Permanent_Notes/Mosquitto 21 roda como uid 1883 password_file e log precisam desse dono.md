---
title: "Mosquitto 2.1 roda como uid 1883: password_file e log precisam desse dono"
type: trap
created: 2026-11-21
moc: "Orquestração de Agentes e Custo de Tokens"
tags: [trap, traycer-dotfiles-control-pc]
candidate_id: "c6f75b10"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Mosquitto 2.1 roda como uid 1883: password_file e log precisam desse dono

## Contexto
A imagem `eclipse-mosquitto:2` é configurada para rodar com privilégios reduzidos, especificamente como o usuário `mosquitto` (UID 1883). No entanto, ao tentar iniciar o Mosquitto com um `password_file` configurado como `root:600` ou um diretório de logs no host, ocorre um loop de reinício.

## Detalhes
- **Problema**: O Mosquitto não consegue acessar o `password_file` ou o diretório de logs devido a permissões insuficientes.
- **Solução**: 
  - Dentro do container, execute `chown mosquitto:mosquitto /etc/mosquitto/passwd` para garantir que o arquivo `password_file` tenha as permissões corretas.
  - Use `rsync --omit-dir-times` ao sincronizar os dados entre o host e o container, para evitar problemas com permissões de UID 1883.

## Próximos passos
- Verificar se a solução funciona no ambiente de produção.
- Documentar o processo de deploy para evitar futuros problemas.

## Conexões
- [[Orquestração de Agentes e Custo de Tokens]]
