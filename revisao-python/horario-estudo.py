import os

os.system("cls")

horas = float(input("quantas horas voce estuda por dia?"))

if horas < 2: 
    print("pouco estudo")
elif horas <= 4:
    print("estudo medio")
else:
    print("muito estudo")