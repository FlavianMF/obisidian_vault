---
title: "ssh só tenta nomes padrão de chave (id_ed25519)"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-dotfiles-control-pc]
candidate_id: "e47bdf0b"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# ssh só tenta nomes padrão de chave (id_ed25519)

## Contexto
O ssh tem um comportamento padrão onde ele procura por chaves privadas em nomes específicos, como `id_rsa`, `id_dsa`, `id_ecdsa`, e `id_ed25519`. Se a chave privada foi gerada com um nome diferente, o ssh não a reconhece e solicita a senha.

## Detalhes
Quando se usa chaves privadas personalizadas, como `flv@wsl`, o ssh não consegue localizá-la automaticamente e, portanto, cai na senha. Para evitar isso, é necessário configurar explicitamente a chave privada no arquivo de configuração do ssh (`~/.ssh/config`).

### Exemplo de configuração
```plaintext
Host tailscale-host
    HostName <hostname ou IP Tailscale>
    IdentityFile ~/.ssh/flv@wsl
```

## Próximos passos
1. Verifique se a chave privada está corretamente configurada no arquivo `~/.ssh/config`.
2. Teste a conexão ssh novamente usando o comando `ssh tailscale-host` ou `ssh -i ~/.ssh/flv@wsl <hostname ou IP Tailscale>`.
3. Se necessário, ajuste as permissões da chave privada para garantir que o ssh possa lê-la (`chmod 600 ~/.ssh/flv@wsl`).

## Conexões
- [[Design de Interface com Agente]]
