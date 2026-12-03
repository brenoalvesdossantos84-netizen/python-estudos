# Exercício 02 — Relatório de vendas

Em um sistema de e-commerce, um banco de dados armazena o histórico de desempenho dos produtos de categorias específicas.

O objetivo deste exercício era analisar esse desempenho por categoria, identificando, por exemplo, quanto a categoria de eletrônicos faturou.

Fazer esse processo manualmente pode ocasionar erros humanos e aumentar o trabalho, pois seria necessário analisar cadastro por cadastro para identificar os valores que contribuíram para o faturamento.

Criei uma função que recebe dois parâmetros, permitindo aumentar sua flexibilidade e aceitando diferentes listas de vendas e diferentes categorias para consulta.

Foi realmente um diferencial utilizar a reutilização e o dinamismo do código neste exercício. Pretendo praticar mais vezes!

O laço `for` percorre nossa lista e realiza um trabalho importante na filtragem dos dados, permitindo uma busca direcionada por meio da categoria solicitada.

Para cada item encontrado, o programa verifica se a categoria corresponde àquela que foi informada. Quando existe essa correspondência, calcula o subtotal daquela venda e acumula as informações nas variáveis `faturamento_total` e `itens_vendidos`.

Aqui registro minha dificuldade com variáveis acumuladoras. Achei um pouco confuso, mas acredito que, com persistência e estudo, conseguirei entender cada vez mais a fundo o que estou produzindo. Neste exercício, o acúmulo acontece durante as repetições, atualizando os valores dessas variáveis.

Por fim, o `return` entrega um dicionário com um resumo organizado das informações, quase como um relatório mesmo. É justamente essa a proposta da função `relatorio_vendas`.

Ainda tenho muito a aprender, mas sigo praticando e buscando compreender cada vez melhor a lógica por trás dos meus códigos.