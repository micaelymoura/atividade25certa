# Crie um programa que pergunte a quantidade de um produto em estoque. Se for igual a 0, exiba “Produto esgotado.” Se for até 5, exiba “Estoque baixo.” Caso contrário, exiba “Estoque normal.”
quantidade= int(input("Qual a quantidade deste produto no estoque? "))
if quantidade== 0:
    print("Produto esgotado.")
elif (quantidade<=5 and quantidade!=0):
    print("Estoque baixo.")
else:
    print("Estoque normal.")