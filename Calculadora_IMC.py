import time #time.sleep()
import os #os.system('cls')
continuar = 1
while continuar == 1:
    print("=-=-=-=-=- [CALCULADORA IMC -=-=-=-=-=")
    massa = float(input("Digite a massa em quilogramas: "))
    altura = float(input("Digite a altura em metros: "))
    imc = massa / (altura **2)
    if massa < 5 or massa > 250 or altura < 0.3 or altura > 2:
        print("Dados inválidos!")
        print("Reiniciando calculadora...")
        time.sleep(3)
        os.system('cls') 
    else:
        os.system('cls')
        print(f"IMC = {imc:.2f}")
        if imc < 18.5:
            print("Abaixo do peso")
        elif 18.5 <= imc <= 24.9:
            print("Peso saudável")
        elif 25.0 <= imc <= 29.9:
            print("Sobrepeso")
        elif 30.0 <= imc <= 34.9:
            print("Obesidade Grau 1")
        elif 35.0 <= imc <= 39.9:
            print("Obesidade Grau 2")
        elif imc >= 40.0:
            print("Obesidade grau 3 (mórbida)")
    continuar = int(input("Você deseja continuar usando? Digite 1 para SIM e 0 para NÃO: "))
    if continuar == 0:
        print("Saindo da calculadora...")
        time.sleep(3)
        os.system('cls')
        break
    elif continuar == 1:
        print("Reiniciando calculadora...")
        time.sleep(3)
        os.system('cls') 
    else:
        print("Valor inválido!")
        break