# crie uma calculadora

numero= float(input("adicione um número:"))
numero2= float(input("adicione outro número:"))
conta= input("escolha uma operação:")
adição = (numero + numero2)
subtração = (numero - numero2)
multiplicação = (numero * numero2)
divisão = (numero / numero2)

# proximo passo

if conta == "adição":
    print(adição)

elif conta == "subtração":
    print(subtração)

elif conta == "multiplicação":
    print(multiplicação)

else:
    conta == "divisão"
    print(divisão)

