#

nome = str(input("digite seu nome:"))
senha = str(input("digite sua senha:"))

while nome == senha:
    print("acesso negado")
    break

else:
    print("acesso permitido")

