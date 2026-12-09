# votação

#votação = dict()

votos = {}

votos["joão"]=14
votos["marcos"]=16
print(votos)
print(votos.values())
soma_votos = sum(votos.values())
print(soma_votos)
qtd_votos = len(votos)
print(qtd_votos)
media_votos = (soma_votos/qtd_votos)
print(media_votos)
