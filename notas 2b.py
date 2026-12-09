# notas

notas_2b = dict()

notas_2b["Gabriel"]=8
notas_2b["Miguel"]=7
notas_2b["Rafaela"]=6
print(notas_2b)
print(notas_2b.values())
soma_notas = sum(notas_2b.values())
print(soma_notas)
qtd_alunos = len(notas_2b)
print(qtd_alunos)
media_alunos = (soma_notas/qtd_alunos)
print(media_alunos)
