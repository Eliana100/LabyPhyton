"""
Desenvolva um programa que calcula o consumo médio de combustível de um veículo. Use os seguintes dados:

* Distância percorrida: 300 km
* Combustível gasto: 25 litros
O programa deve calcular o consumo médio (km/l) e exibir todos os dados da viagem, incluindo o resultado final arredondado para duas casas decimais.

"""
import math

Distancia = 300
CombustivelGasto = 25

Consumo = Distancia / CombustivelGasto

print(f"A distancia percorrida foi {Distancia} O consumo de combustivel foi de {CombustivelGasto} O consumo médio foi de {round(Consumo, 2)}")