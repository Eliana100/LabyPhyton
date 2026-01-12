"""
Desenvolva um programa que calcula o desconto em uma loja. Use as seguintes informações:

* Nome do produto: "Camiseta"
* Preço original: R$ 50.00
* Porcentagem de desconto: 20%
O programa deve calcular o valor do desconto e o preço final, exibindo todos os detalhes.

"""
nomeDoProduto = "Camiseta"
Produto = 50
Desconto = 20

calculo = (Produto * Desconto)/100
precoFinal = Produto - calculo

print(f"Nome do produto: {nomeDoProduto} \n Preço original: R$ {Produto} \n Desconto: {Desconto}% \n Preço final a ser pago: R$ {precoFinal}")