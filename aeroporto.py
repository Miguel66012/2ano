# aeroporto

visto = str(input("ele tem visto?(sim/não):"))
contador = 1
print(visto)

while visto != "sim":
    print("não pode entrar no país")
    contador = contador +1
    visto = str(input("ele tem visto?(sim/não):"))

print("acesso permitido")







