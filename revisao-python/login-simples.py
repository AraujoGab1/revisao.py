import os
os.system("cls")

usuario = input("usuario: ")
senha = input("senha: ")

if usuario == "admin" and senha == "123": 
    print("acesso liberado")
else:
    print("acesso negado")
    