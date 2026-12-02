---
title: "Rede com Fortinet bloqueia huggingface.co e intercepta TLS: baixe o modelo do GitHub Releases"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-dotfiles-keen-moose-56702add76f3]
candidate_id: "1e178cc3"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# Rede com Fortinet bloqueia huggingface.co e intercepta TLS: baixe o modelo do GitHub Releases

## Contexto
A rede de segurança Fortinet bloqueia o acesso a `huggingface.co`, resultando em um erro de verificação de certificado ao tentar acessar o site. A CA do appliance não está incluída no trust store, impedindo a verificação do certificado.

## Detalhes
- **Filtro AI**: FortiGuard bloqueia o tráfego para `huggingface.co`.
- **Erro de Certificado**: `unable to verify the first certificate; curl -k so devolve HTML de bloqueio`.
- **GitHub Releases**: O acesso a `github-releases` passa, permitindo o download do modelo `parakeet-tdt-0.6b-v3`.
- **Modelo**: O modelo vem do release `k2-fsa/sherpa-onnx (asr-models)` com SHA-256 pinado.
- **Verificação de SHA-256**: O SHA-256 do modelo pode ser verificado usando a API do GitHub.

## Próximos Passos
1. Verificar se a CA do Fortinet está corretamente configurada no trust store.
2. Usar o comando `curl -k` como uma alternativa temporária para baixar o modelo.
3. Confirmar a verificação SHA-256 do modelo usando a API do GitHub.

## Conexões
- [[Design de Interface com Agente]]
