---
title: "WSL2 monta disco como read-only por ext4 corrompido no vhdx - fsck via --mount --bare resolve"
type: concept
tags: [wsl, ext4, filesystem, troubleshooting, fsck, vhdx]
created: 2026-11-23
moc: "Tecnologias Web"
provenance: manual
confidence: low
---

# WSL2 monta disco como read-only por ext4 corrompido no vhdx - fsck via --mount --bare resolve

## Contexto
Distro Ubuntu no WSL2 passou a montar a raiz como read-only, com o aviso:

```
wsl: An error occurred mounting the distribution disk, it was mounted read-only as a fallback.
wsl: See recovery instructions on: https://aka.ms/wsldiskmountrecovery
```

Sintomas: `mkdir`, `rm` e gravação de `.zsh_history` falhando com `Read-only file system`.

## Diagnóstico (eliminação de causas)
Testado nesta ordem, sem efeito:
1. `wsl --shutdown` + reabrir a distro — não resolveu (descarta sessão de VM não finalizada).
2. Fast Startup do Windows ligado (`HiberbootEnabled=1`) foi encontrado e desligado (`powercfg /h off`), seguido de **reinício completo do Windows** (Restart, não Shutdown) — não resolveu. Fast Startup era suspeito plausível mas não era a causa aqui.
3. `fsutil dirty query C:` — disco NTFS host limpo, descarta dirty bit do volume Windows.

Causa real: corrupção no próprio filesystem ext4 dentro do `ext4.vhdx` (journal sujo, bitmap de blocos divergente, inodes órfãos). O fallback read-only do WSL2 é justamente a proteção contra montar um ext4 inconsistente como rw.

## Correção
O WSL2 desta versão não tem `wsl --manage <distro> --repair` (retorna `E_INVALIDARG`). Reparo manual via disco bruto:

```powershell
wsl --shutdown
wsl --mount --vhd "C:\Users\<user>\AppData\Local\Packages\<PacoteDaDistro>\LocalState\ext4.vhdx" --bare
```

O disco aparece como dispositivo bruto (sem tabela de partição) em **qualquer outra distro WSL2 em execução** — não na própria distro dona do vhdx, pois ela entra em conflito consigo mesma (`ERROR_SHARING_VIOLATION`, o arquivo já está em uso pelo processo que seria a própria distro tentando montá-lo de novo). Identificar o device pelo tamanho lógico (o padrão do WSL2 é 1 TiB virtual, thin-provisioned — não confundir com o tamanho real do arquivo `.vhdx` no NTFS, que é bem menor):

```powershell
wsl -d <outra-distro> -u root -- lsblk -o NAME,SIZE,RO,TYPE,MOUNTPOINT -b
```

Rodar `fsck` como root nesse device (sem tabela de partição — ext4 direto no disco, não `/dev/sdX1`):

```powershell
wsl -d <outra-distro> -u root -- fsck -fy /dev/sdX
```

Exit code `1` do `fsck` é esperado e significa "erros corrigidos", não falha. Depois:

```powershell
wsl --unmount "C:\...\ext4.vhdx"
wsl -d <distro-original>
```

Mount volta a `rw`.

## Próximos passos / prevenção
- Fast Startup permanece desligado (`powercfg /h off`) mesmo não tendo sido a causa raiz deste incidente — reduz a chance de futuras inconsistências de desligamento que poderiam corromper o vhdx do WSL2.
- Se o erro recorrer, ir direto para o fsck via `--mount --bare` em vez de tentar `--shutdown`/restart primeiro.

## Conexões
- [[pageReportingfalse no wslconfig impede o WSL2 de devolver RAM ao Windows]]
- [[WSL mirrored app do Windows ocupa porta do Supabase local|WSL mirrored: app do Windows ocupa porta do Supabase local]]
