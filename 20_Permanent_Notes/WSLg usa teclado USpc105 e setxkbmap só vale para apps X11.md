---
title: "WSLg usa teclado US/pc105 e setxkbmap só vale para apps X11"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-spry-squid-97c1a72bcb40]
candidate_id: "7ee2ee48"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# WSLg usa teclado US/pc105 e setxkbmap só vale para apps X11

## Contexto
No Windows Subsystem for Linux (WSL), o WSLg é o componente responsável por renderizar gráficos. No entanto, ele usa o teclado do modelo US/pc105 por padrão, o que pode causar problemas com teclados brasileiros como o ABNT2.

## Detalhes
Quando se usa `setxkbmap -model abnt2 -layout br` no `.zshrc`, o teclado ABNT2 é configurado corretamente para aplicativos X11. No entanto, aplicativos nativos do Wayland seguem o layout do Windows.

Para resolver isso, é necessário configurar o teclado globalmente em `/etc/default/keyboard`. Isso garante que todos os aplicativos, independentemente de serem X11 ou Wayland, usem o teclado ABNT2.

## Próximos passos
1. Adicionar `setxkbmap -model abnt2 -layout br` ao `.zshrc`, condicionado a `DISPLAY`.
2. Editar `/etc/default/keyboard` para configurar o teclado globalmente.
3. Reboot ou reiniciar o WSLg para aplicar as mudanças.

## Conexões
- [[Design de Interface com Agente]]
