"""
Crie um programa que converte um valor em reais para dólares e euros. Use os seguintes dados:

* Valor em reais: R$ 100.00
* Taxa do dólar: R$ 5.20
* Taxa do euro: R$ 6.15
O programa deve calcular e exibir os valores convertidos, arredondando para duas casas decimais.

"""

valorReal = 100.00
Dolar = 5.20
Euro = 6.15

converteDolar = round((valorReal / Dolar), 2)
converteEuro = round((valorReal / Euro), 2)

print(f"Valor: {valorReal} convertido em Dolar: {converteDolar} \nValor: {valorReal} convertido em Euro: {converteEuro}")