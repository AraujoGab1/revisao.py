import os 

os.system("cls")

cor = input("digite a cor do semafaro: ")

if cor == "verde":
    print("pode passar")
elif cor == "amarelo":
    print("atencao")
elif cor == "vermelho":
    print("pare")
else:
    print("cor invalida")