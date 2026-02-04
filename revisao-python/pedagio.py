import os 

os.system("cls")

tipo = int(input("1-carro  2-moto 3-caminhao:"))

if tipo == 1:
    print("valor: 10 reais")
elif tipo == 2:
    print("valor: 5 reais") 
elif tipo == 3:
    print("valor: 20 reais")
else:
    print("tipo invalido")
