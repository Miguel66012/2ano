# jogo da forca

palavra = "tecnologia"
letras_descobertas = ['_','_','_','_','_','_','_','_','_','_']
tentativas = 6

print("bem-vindo ao jogo da forca!")

while tentativas > 0 and'_' in letras_descobertas:
    print("palavra:"," ".join(letras_descobertas))
    letra = input("digite uma letra:")

if letra in palavra:
    for i in range(len(palavra)):
      if palavra[i] == letra:
          letras_descobertas[i] = letra
    print("acertou!")
else:
    tentativas -= 1
    print("errou! tentativas restantes:",tentativas)

if "_"not in letras_descobertas:
    print("parabéns!você venceu,a palavra é",palavra)

else:
    print("você perdeu! a palavra era:",palavra)


