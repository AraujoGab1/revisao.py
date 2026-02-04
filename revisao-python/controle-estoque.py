import os 

os.system("cls")

qtd = int (input("quantidade em estoque: "))

if qtd < 5: 
  print("estoque baixo!")
else:
  print("estoque ok")
  