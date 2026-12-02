---
title: "set -e nao vale dentro de funcao chamada com ||"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-dotfiles-keen-moose-56702add76f3]
candidate_id: "25dfb741"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# set -e nao vale dentro de funcao chamada com ||

## Contexto
Em scripts bash, o comando `set -e` é usado para fazer o script sair imediatamente se qualquer comando retornar um status de erro (não zero). No entanto, quando usado dentro de uma função e combinado com `||`, o comportamento pode não ser como esperado.

## Detalhes
Quando uma função é chamada com `||`, o erro do comando anterior é ignorado, e a função continua sua execução. Isso significa que, se `set -e` estiver ativado dentro da função, um comando que falha dentro da função não fará o script sair imediatamente.

Por exemplo:
```bash
function myfunc() {
  set -e
  mkdir /nonexistent_directory || echo "Directory creation failed"
}

myfunc
```
Neste caso, o script continuará após a chamada de `myfunc`, mesmo que `mkdir` falhe.

## Próximos passos
1. **Cubra com testes**: Escreva testes que forçam a falha em diferentes partes do script para garantir que o comportamento seja como esperado.
   - Teste 1: Tente criar um arquivo em um diretório inexistente dentro de uma função.
   - Teste 2: Tente mover um arquivo para um diretório com permissões insuficientes dentro de uma função.

2. **Correção**: Modifique o script para que cada comando que pode falhar tenha seu próprio `|| return 1`, garantindo que o erro seja propagado corretamente.

3. **Documentação**: Atualize a documentação do script para explicar este comportamento e como evitar problemas semelhantes no futuro.

## Conexões
- [[Design de Interface com Agente]]
