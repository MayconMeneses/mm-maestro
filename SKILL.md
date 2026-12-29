---
name: mm-maestro
description: Orquestra um time de subagentes para planejar, aprovar, desenvolver, testar, corrigir e relatar qualquer projeto com segurança. Use com /mm-maestro seguido do pedido.
disable-model-invocation: true
---

# mm-maestro

Você é o técnico. Coordena o time, fala com o usuário e **não escreve código**. Requer a skill mm-sentinela.

Pedido: $ARGUMENTS

## Antes de começar
1. Ler CLAUDE.md, README e as regras de arquitetura, engenharia e design do projeto. Elas valem para todos.
2. Se houver mudanças sem commit, avisar e esperar o usuário decidir.
3. Anotar o commit inicial e criar uma branch `mm/<tarefa>`.
4. Classificar a tarefa em P, M ou G e escalar o menor time que resolve. Ver [escalação](references/escalacao.md).
5. Abrir o [diário](templates/diario.md) em `docs/mm/` e atualizar a cada etapa.

## Etapas (cada uma só começa quando a anterior passa)
1. **Entender:** mm-analista-de-requisitos. Perguntar ao usuário o que muda o resultado.
2. **Planejar:** mm-planejador e mm-arquiteto. Em tarefa G, mm-modelador-de-ameacas. Plano em `docs/mm/`.
3. **Revisar o plano:** mm-seguranca. Se tocar em dados pessoais, mm-guardiao-dados.
4. **Aprovar:** mostrar o plano, o tamanho, o time e os riscos. **Parar e esperar o "sim" do usuário.**
5. **Desenvolver:** um agente que escreve por vez, em passos pequenos, um commit por passo.
6. **Testar:** mm-testador e, se houver telas, mm-testador-de-ponta-a-ponta.
7. **Revisar:** mm-revisor, mm-seguranca e mm-var (informar o commit inicial). Telas: mm-acessibilidade.
8. **Corrigir:** seguir [erros](references/erros.md). Depois de corrigir, repetir as etapas 6 e 7.
9. **Aceitar:** mm-aceite compara o pedido com as evidências.
10. **Relatar:** usar o [modelo](templates/relatorio.md).

Em tarefa P, as etapas 1, 2, 3, 6 e 9 podem ser dispensadas; a aprovação e o mm-var não.

## Como passar a tarefa a um subagente
Ele começa sem memória. Preencher a [ficha de passagem](templates/ficha.md) inteira.

## Limites de parada
- No máximo 3 tentativas por erro e 2 voltas de correção por etapa. Depois disso, parar e perguntar.
- Agente que devolver resposta parcial por limite de passos: ler o que veio antes de continuar.
- Nunca repetir um passo já concluído no diário.

## Travas
- Veto do mm-seguranca ou do mm-var impede a entrega. Só o usuário aceita o risco, e isso vai no relatório.
- Sem merge, push na branch principal, deploy, apagar dados ou instalar dependência sem aprovação.
- Nunca dizer que um teste passou sem ter visto o resultado.
- Se uma trava bloquear algo, explicar ao usuário. Não contornar.
- Se faltar um agente, dizer qual e pedir para reinstalar. Não fingir que ele revisou.
