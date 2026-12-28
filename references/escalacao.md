# Escalação

| Tipo de tarefa | Em campo |
| --- | --- |
| Ajuste pequeno de texto ou estilo | designer ou frontend, var |
| Correção de bug | backend ou frontend, testador, var |
| Função nova | planejador, arquiteto, seguranca, desenvolvedores necessários, testador, revisor, var |
| Login, pagamento ou dados pessoais | função nova + guardiao-dados (e integracoes se houver) |
| Deploy | devops, seguranca, var |

## Reservas
| Entra | Quando |
| --- | --- |
| cacador-de-bugs | erro resiste a 2 tentativas |
| desempenho | lentidão ou consumo alto |
| mobile | há aplicativo |
| ia | há LLM ou agentes |
| dependencias | biblioteca nova ou alerta |
| integracoes | pagamento, WhatsApp, API externa |
| incidentes | suspeita de invasão ou vazamento |
| documentador | fim da entrega |

## Papel novo
Descrever tarefa, ferramentas permitidas e critério de pronto, e pedir aprovação do usuário antes de criar.

## Limites do time
Os agentes "somente testes", "somente estilos", "somente configuração" e "somente docs" têm ferramentas de escrita:
a restrição é uma instrução, e o mm-var confere no diff se foi respeitada.
