# calcular média nota classe

soma_notas = 0
qtd_notas = 0
notadigitada = float(input("digite nota"))

while notadigitada != -1:
    soma_notas = soma_notas + notadigitada
    qtd_notas = qtd_notas + 1
    print(soma_notas)
    print(qtd_notas)
    notadigitada = float(input("digite nota"))

if qtd_notas >0:
    media = soma_nota / qtd_notas
    print(media)

else:
    print("precisa de notas p/ fazer a media")





