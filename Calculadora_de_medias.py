import time
import os
while True:
    print("-+-+-+-+-+-+-+-+ CALCULADORA DE MÉDIAS +-+-+-+-+-+-+-+-")
    print("[1] Para Média Aritmética")
    print("[2] Para Média Ponderada")
    print("[3] Para sair do programa")
    escolha = input("Escolha uma opção entre 1 e 3: ")
    os.system('cls')
    if escolha == "1" or escolha == "2":
        escolha = int(escolha)
    elif escolha == "3":
        os.system('cls')
        print("Saindo do programa...")
        time.sleep(3)
        break
    else:
        print("Escolha inválida! Escolha uma opção entre 1 e 3.")
        time.sleep(3)
        os.system('cls')
        continue
    if escolha == 1:
        quant = int(input("Digite o número de notas a serem calculadas: "))
        if quant <= 0:
            print("Quantidade inválida, insira um número de notas maior que 0. ")
            continue
        notas = []
        for i in range(quant):
            while True:
                nota = input(f"Digite a nota {i+1}: ")
                if nota.replace('.', '', 1).isdigit() and 0 <= float(nota) <= 10:
                    notas.append(float(nota))
                    break
                else:
                    print("Nota inválida! A nota precisa estar entre 1 e 10. ")
        media = sum(notas) / (quant)
        print(f"A sua média aritmética é: {media:.2f}")
    elif escolha == 2:
        quant = int(input("Digite o número de notas a serem calculadas: "))
        if quant <= 0:
            print("Quantidade inválida, insira um número de notas maior que 0. ")
            continue
        notas = []
        pesos = []
        for i in range(quant):
            while True:
                nota = input(f"Digite a nota {i+1}: ")
                if nota.replace('.', '', 1).isdigit() and 0 <= float(nota) <= 10:
                    notas.append(float(nota))
                    break
                else:
                    print("Nota inválida! A nota precisa estar entre 1 e 10. ")
            while True:
                peso = input(f"Digite o peso da nota {i+1}: ")
                if peso.replace('.', '', 1).isdigit() and float(peso) > 0:
                    pesos.append(float(peso))
                    break
                else:
                    print("Peso inválido! O peso da nota precisa estar entre 1 e 10. ")
        somapesos = sum(pesos)
        soma_pond = 0
        for i in range (quant):
            soma_pond += notas[i] * pesos[i]
            media_pond = soma_pond / somapesos
        print(f"A média ponderada é: {media_pond:.2f}")
    continuar = 1
    continuar = int(input("Você deseja continuar? Digite 1 para sim e 0 para não: "))
    if continuar == 1:
        print("Reiniciando o programa...")
        time.sleep(3)
        os.system('cls')
        continue
    if continuar == 0:
        print("Saindo da calculadora...")
        time.sleep(3)
        os.system('cls')
        break
    else: 
        print("Entrada inválida! Reiniciando o programa...")
        time.sleep(3)
        os.system('cls')
        continue