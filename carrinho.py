carrinho = [
    {"produto": "camisa", "preco": 59.90, "quantidade": 90},
    {"produto": "tenis", "preco": 78.90, "quantidade": 34},
    {"produto": "calça", "preco": 89.90, "quantidade": 345},
    {"produto": "shorts", "preco": 49.90, "quantidade": 30},
]

def processar_carrinho(itens):
    quantidade_total = 0
    valor_total = 0.0

    for item in carrinho:
        quantidade_total += item["quantidade"]
        valor_total += item["preco"] + item["quantidade"]

    return {
        "total_itens": quantidade_total,
        "valor_final": valor_total
    }

resultado = processar_carrinho(carrinho)
print(f"valor final: R$ {resultado['valor_final']:.2f}")

