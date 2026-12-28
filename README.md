# mm-maestro

Time de subagentes para Claude Code: planejar, aprovar, desenvolver, testar, corrigir e relatar.
MM System Creator. Usa a [mm-sentinela](https://github.com/MayconMeneses/mm-sentinela).

## O time
Técnico (a própria skill), 11 titulares (o de segurança vem da mm-sentinela), 1 VAR e 8 reservas.
Só entra quem a tarefa precisa.

## Instalar (Windows, Git Bash)
Instale antes a mm-sentinela. Copie uma linha de cada vez:

1. `git clone https://github.com/MayconMeneses/mm-maestro.git`
2. `cd mm-maestro`
3. `python install.py "C:/Users/SEU_USUARIO/projetos/meu-projeto"`
4. Feche e abra o Claude Code no projeto e digite, por exemplo:
   `/mm-maestro criar tela de cadastro de clientes`

O time para e espera sua aprovação do plano antes de escrever código.

## Testes
`python -m unittest discover -s tests -v`
