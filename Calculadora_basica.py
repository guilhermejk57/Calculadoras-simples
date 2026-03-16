import time
import os
while True:
    print(">>>>>>>>>> CALCULADORA <<<<<<<<<<")
    print("[1] Para Soma")
    print("[2] Para Subtração")
    print("[3] Para Multiplicação")
    print("[4] Para Divisão")
    print("[5] Para sair do programa")
    escolha = input("Escolha uma opção entre 1 e 5: ")
    os.system('cls')
    if escolha == "1" or escolha == "2" or escolha == "3" or escolha == "4":
        escolha = int(escolha)
    elif escolha == "5":
        os.system('cls')
        print("Saindo do programa...")
        time.sleep(3)
        break
    else:
        print("Escolha inválida! Escolha uma opção entre 1 e 5:")
        time.sleep(3)
        os.system('cls')
        continue
    num = input("Digite um numero inteiro entre 1 e 10: ")
    if num.isdigit():
        num = int(num)
        if num < 0 or num > 10:
            print("Número inválido! insira um outro número entre 1 e 10. ")
            os.system('cls')
            continue
    else: 
        print("Caracteres inválidos! Insira um número entre 1 e 10. ")
        os.system('cls')
        continue
    if escolha == 1:
        os.system('cls')
        print(f"SOMA DO NÚMERO {num}:")
        for i in range(1, 11):
            print(f"{num} + {i} = {num + i}")
    elif escolha == 2:
        os.system('cls')
        print(f"SUBTRAÇÃO DO NÚMERO {num}:")
        for i in range(1, 11):
            print(f"{num} - {i} = {num - i}")
    elif escolha == 3:
        os.system('cls')
        print(f"MULTIPLICAÇÃO DO NÚMERO {num}:")
        for i in range(1, 11):
            print(f"{num} * {i} = {num * i}")
    elif escolha == 4:
        os.system('cls')
        print(f"DIVISÃO DO NÚMERO {num:.2f}:")
        for i in range(1, 11):
            print(f"{num} / {i} = {num / i}")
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