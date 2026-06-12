import os

mensagem = "Bem-vindo(a) ao PyCar"
borda = "="*len(mensagem)
opcoes_menu = ["Listar veículos", "Alugar veículo", "Devolver veículo"]
lista_de_veiculos = [
    {"modelo": "Ford KA",        "valor": 50},
    {"modelo": "Fiat Uno",       "valor": 45},
    {"modelo": "VW Gol",         "valor": 55},
    {"modelo": "Chevrolet Onix", "valor": 60},
    {"modelo": "Hyundai HB20",   "valor": 65},
    {"modelo": "Toyota Etios",   "valor": 58},
    {"modelo": "Renault Kwid",   "valor": 48},
    {"modelo": "Fiat Mobi",      "valor": 42},
]

def exibir_menu():
    for i, opcao in enumerate(opcoes_menu, start=1):
        print(f"{i} - {opcao}")

def exibir_veiculos():
    for i, veiculo in enumerate(lista_de_veiculos, start=1):
        print(f"{[i]} {veiculo["modelo"]} - R$ {veiculo["valor"]}")

def limpar_tela():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

print(borda)
print(mensagem)
print(borda)

print()
exibir_menu()

opcao_selecionada = int(input("\nO que deseja fazer? "))

if opcao_selecionada == 1:
    limpar_tela()
    exibir_veiculos()
elif opcao_selecionada == 2:
    limpar_tela()
    print("Escolheu 2")
else:
    limpar_tela()
    print("Escolheu 3")