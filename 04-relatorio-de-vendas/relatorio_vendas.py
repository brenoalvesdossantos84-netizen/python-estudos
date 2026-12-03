vendas = [
    {"produto": "Teclado Mecânico", "categoria": "eletronicos", "preco": 250.00, "quantidade": 2},
    {"produto": "Camiseta Tech", "categoria": "vestuario", "preco": 79.90, "quantidade": 5},
    {"produto": "Mouse Gamer", "categoria": "eletronicos", "preco": 120.00, "quantidade": 3},
    {"produto": "Calça Jeans", "categoria": "vestuario", "preco": 150.00, "quantidade": 1},
    {"produto": "Monitor 24'", "categoria": "eletronicos", "preco": 800.00, "quantidade": 1},
]

def relatorio_vendas(lista_vendas, categoria_desejada):
    faturamento_total = 0.0
    itens_vendidos = 0

    for item in lista_vendas:
        if item['categoria'] == categoria_desejada:
            itens_vendidos += item['quantidade']
            faturamento_total += item['preco'] * item['quantidade']

    return {
        "categoria": categoria_desejada,
        "total_faturado": faturamento_total,
        "quantidade": itens_vendidos
    }

resultado = relatorio_vendas(vendas, 'eletronicos')
print(resultado)

