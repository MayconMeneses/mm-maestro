# Escalação

## Tamanho

| Tamanho | Quando | Fluxo |
| --- | --- | --- |
| P | texto, estilo, correção localizada sem dado sensível | 1 que escreve + var |
| M | função ou correção em vários arquivos | requisitos, planejador, seguranca, desenvolvedores, testador, revisor, var, aceite |
| G | login, pagamento, dado pessoal, arquitetura, deploy | M + arquiteto, modelador-de-ameacas, guardiao-dados, testador-de-ponta-a-ponta, advogado-do-diabo |

Login, pagamento e dado pessoal são sempre G, mesmo que a mudança pareça pequena.
Em cada momento, de 3 a 5 agentes. O restante entra por etapa.

## Titulares por setor

| Setor | Agentes |
| --- | --- |
| Planejamento | analista-de-requisitos, planejador, arquiteto, modelador-de-ameacas |
| Desenvolvimento | backend, api-e-contratos, banco-de-dados, frontend, designer, devops |
| Segurança | seguranca (veto), guardiao-dados, dependencias |
| Qualidade | testador, testador-de-ponta-a-ponta, revisor, acessibilidade, desempenho, aceite |

E o var, que confere tudo.

## Reservas

| Entra | Quando |
| --- | --- |
| cacador-de-bugs | erro resiste a 2 tentativas |
| mobile | há aplicativo |
| ia | há LLM ou agentes |
| integracoes | pagamento, WhatsApp, API externa |
| incidentes | suspeita de invasão ou vazamento |
| pesquisador | falta informação atual |
| advogado-do-diabo | decisão cara ou difícil de desfazer |
| documentador | fim da entrega |

## Times em paralelo (opcional e experimental)

Só para revisão e investigação, nunca para escrever no mesmo código. Precisa que o usuário ligue
`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`. Nesse modo o líder aprova sozinho os planos dos colegas, então a
aprovação do plano continua sendo pedida ao usuário.

## Papel novo

Descrever tarefa, ferramentas permitidas e critério de pronto, e pedir aprovação do usuário antes de criar.

## Limites do time

Os agentes "somente testes", "somente estilos", "somente configuração" e "somente docs" têm ferramentas de escrita:
a restrição é uma instrução, e o var confere no diff se foi respeitada.
