import os 

os.system("cls")

import random

sorteado = random.randint(1,10)
palpite = int(input("digite seu palpite: "))

if palpite == sorteado:
    print("acertou!")
else:
    print("errou! o numero era:", sorteado)