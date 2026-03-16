import time
import os
while True:
    print(">>>>>>>>>> CALCULADORA DE MEDIDAS DE COMPRIMENTO <<<<<<<<<<")
    print("[1] Converter de centímetros (cm) para metros (m)")
    print("[2] Converter de centímetros (cm) para quilômetros (km)")
    print("[3] Converter de metros (m) para centímetros (cm)")
    print("[4] Converter de metros (m) para quilômetros (km)")
    print("[5] Converter de quilômetros (km) para centímetros (cm)")
    print("[6] Converter de quilômetros (km) para metros (m)")
    print("[7] Sair do programa")
    escolha = input("Escolha uma opção entre 1 e 7: ")
    os.system('cls')
    if escolha == "1" or escolha == "2" or escolha == "3" or escolha == "4" or escolha == "5" or escolha == "6":
        escolha = int(escolha)
    elif escolha == "7":
        os.system('cls')
        print("Saindo do programa...")
        time.sleep(3)
        break
    else:
        print("Escolha inválida! Escolha uma opção entre 1 e 7")
        time.sleep(3)
        os.system('cls')
        continue
    if escolha == 1:
        os.system('cls')
        medida = float(input("Digite a medida em centimetros a ser convertida para metros: "))
        resultado = medida / 100
        print(f"A medida em metros é {resultado}m")
    elif escolha == 2:
        os.system('cls')
        medida = float(input("Digite a medida em centimetros a ser convertida para quilômetros: "))
        resultado = medida / 100000
        print(f"A medida em quilômetros é {resultado}km")
    elif escolha == 3:
        os.system('cls')
        medida = float(input("Digite a medida em metros a ser convertida para centimetros: "))
        resultado = medida * 100
        print(f"A medida em centimetros é {resultado}cm")
    elif escolha == 4:
        os.system('cls')
        medida = float(input("Digite a medida em metros a ser convertida para quilômetros: "))
        resultado = medida / 1000
        print(f"A medida em quilômetros é {resultado}km")
    elif escolha == 5:
        os.system('cls')
        medida = float(input("Digite a medida em quilômetros a ser convertida para centimetros: "))
        resultado = medida * 100000
        print(f"A medida em centimetros é {resultado}cm")
    elif escolha == 6:
        os.system('cls')
        medida = float(input("Digite a medida em quilômetros a ser convertida para metros: "))
        resultado = medida * 1000
        print(f"A medida em metros é {resultado}m")
    if medida <= 0:
        os.system('cls')
        print("Medida inválida! O programa trabalha apenas com números maiores que zero.")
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