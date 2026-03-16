import time
import os
continuar = 1
while continuar == 1:
    print("_-_-_-_-_-_- CONVERSÃO DE DINHEIRO -_-_-_-_-_-_")
    print("[1] Converter Real para Dólar")
    print("[2] Converter de Real para Euro")
    print("[3] Converter de Dólar para Real")
    print("[4] Converter de Euro para Real")
    print("[5] Sair do programa")
    escolha = int(input("Escolha uma opção entre 1 e 5: "))
    if escolha < 0 or escolha > 5:
        os.system('cls')
        print("Número inválido!")
        time.sleep(2)
        os.system('cls') 
    elif escolha == 1:
        os.system('cls')
        valor = float(input("Digite um valor em Real a ser convertido para Dólar: "))
        print(f"O valor em Dólar é US${valor * 0.17:.2f}")
    elif escolha == 2: 
        os.system('cls')
        valor = float(input("Digite um valor em Real a ser convertido para Euro: "))
        print(f"O valor em Euro é €{valor * 0.16:.2f}")
    elif escolha == 3:
        os.system('cls')
        valor = float(input("Digite um valor em Dólar a ser convertido para Real: "))
        print(f"O valor em Real é R${valor * 5.77:.2f}")
    elif escolha == 4:
        os.system('cls')
        valor = float(input("Digite um valor em Euro a ser convertido para Real: "))
        print(f"O valor em Real é R${valor * 6.27:.2f}")
    elif escolha == 5:
        print("Saindo do programa...")
        time.sleep(3)
        os.system('cls')
        break
    elif valor < 0:
        os.system('cls')
        print("Valor inválido!")
        print("Reiniciando o programa...")
        time.sleep(3)
        os.system('cls') 
    continuar = int(input("Você deseja continuar usando? Digite 1 para SIM e 0 para NÃO: "))
    if continuar == 0:
        print("Saindo do programa...")
        time.sleep(3)
        os.system('cls')
        break
    elif continuar == 1:
        print("Reiniciando o programa...")
        time.sleep(3)
        os.system('cls') 
    elif continuar < 0 or continuar > 1:
        print("Número inválido!")
        continuar = 0
        print("Saindo do programa...")
        time.sleep(3)
        os.system('cls')
        break