#atividade 1
nome = "Edward"
nota_prova = 8.5
serie = "3º Ano"
turma = "DSB"

print(f"Olá, meu nome é {nome}, estudo no {serie}{turma} e tirei {nota_prova} na prova escrita.")

#atividade 2
atividades_fim_de_semana = [
    "estudar",
    "jogar",
    "dormir"
]

for i, atividade in enumerate(atividades_fim_de_semana, 1):
    print(f"{i}. {atividade}")

#atividade 3
nota = 8.5
if nota > 5.0:
    print("Aprovado! Sua nota foi maior que a média.")
else:
    print("Reprovado! Sua nota foi menor ou igual à média.")

#atividade 4
def calcular_consumo_agua(peso):
    """
    Calcula e mostra a quantidade de litros de água
    diários com base no peso.
    """
    qtd_litros = 0.035 * peso
    print(f"Para um peso de {peso}kg, o consumo diário ideal é: {qtd_litros:.2f} litros.")

calcular_consumo_agua(70)

#atividade 5
lista_tarefas = ["lavar louça", "estudar", "jogar", "descansar"]

encontrado = False

for item in lista_tarefas:
    if item == "estudar":
        encontrado = True
        break
if encontrado:
    print("A palavra 'estudar' existe na lista.")
else:
    print("A palavra 'estudar' não existe na lista.")

#atividade 6
contador = 1
while contador <= 128:
    print(contador)
    contador *= 2



