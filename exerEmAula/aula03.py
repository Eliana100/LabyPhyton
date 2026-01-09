"""
Uso de if, elif e else
"""

idade = int(input("Digite sua idade: "))

if idade < 12:
        print("Você é uma criança")
elif idade <= 18 :
        print("Você é um adolescente")
elif idade <= 60:
        print("Você é um adulto")
else:
        print("Você é um idoso")

"""
Aluno aprovado ou reprovado | Uso de lambda
"""
verificarResult = lambda nota: "Aprovado" if nota >=6 else "Resprovado"
nota = float(input("Digite a nota do aluno"))
print(verificarResult(nota))


"""
Versão def que é uma função python
"""

def verificarResultado(notaa):
        if notaa >=6:
                return "Aprovado"
        else:
                return "Reprovado"
        
        
notaa = float(input("Digite a nota do aluno: "))
print(verificarResultado(notaa))