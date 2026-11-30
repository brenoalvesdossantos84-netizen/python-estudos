# Exercício 01 — Funções e repetições

Neste código, eu precisava criar um fechamento de carrinho de compras. A demanda consistia em simular o fechamento de um carrinho de compras de um e-commerce.

Então, comecei criando uma lista de dicionários, contendo os dados dos produtos adicionados ao carrinho.

Utilizei a função `processar_carrinho`. Escolhi esse nome justamente porque vamos analisar os itens que existem dentro do carrinho. Inclusive, por isso o parâmetro da função se chama `itens`.

Dentro da função, temos duas variáveis independentes, porque eu precisava de um lugar para guardar os valores que seriam acumulados durante o laço `for`: a quantidade total de produtos e o valor total da compra.

Com o laço `for`, percorremos os itens do carrinho e acumulamos os valores por meio do operador `+=`.

Aqui foi a parte em que travei durante alguns minutos. Por mais que eu soubesse que o incremento soma e atribui esse valor à variável, na prática, era confuso para mim. Então, utilizei a IA como apoio para esclarecer minhas dúvidas e incertezas referentes ao código.

Aprendi que o valor atualizado da variável passa a ser o resultado da operação. Ou seja, ela acumula o valor que já possuía com o novo valor recebido a cada repetição.

Em seguida, temos o `return`, que vai me entregar o fechamento desse carrinho com o total de itens e o valor do pedido.

A variável `resultado` precisava armazenar o que o `return` iria entregar. Fiz isso atribuindo a ela a chamada da função, passando o carrinho de compras como argumento.

Por fim, temos o `print()`, para exibir o resultado na tela. Também utilizei a formatação `.2f` para apresentar o valor com duas casas decimais, já que estamos trabalhando com valores monetários.

Este foi o código. Ainda tenho muito que aprender, mas trarei mais exercícios práticos com o passar do tempo. Vou continuar praticando para que o domínio dessa linguagem esteja em minhas mãos.

**A lógica está no programador.**

Obrigado!