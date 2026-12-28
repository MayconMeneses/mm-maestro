# Quando der erro

1. Reproduzir e ler a mensagem completa.
2. Tentativa 1: corrigir a causa mais provável.
3. Tentativa 2: abordagem diferente, partindo do que a primeira mostrou.
4. Tentativa 3: chamar mm-cacador-de-bugs com o histórico.
5. Ainda falhou: parar. Informar o erro, o que foi tentado, o estado do código e as opções.

Proibido: repetir a mesma tentativa, apagar teste ou validação, engolir a exceção ou dizer que resolveu sem prova.
A correção só conta quando um teste que falhava passa a passar.
Desfazer tentativa ruim com `git revert` ou editando o arquivo; nunca com `reset --hard`.
