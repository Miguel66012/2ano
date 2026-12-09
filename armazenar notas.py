# armazenar notas atraves de entradas

nome = str(input("informe o nome do aluno:"))
notas = float(input("informe a nota do aluno:"))

notas_turma2b= {}
notas_turma2b[nome]=notas

print(notas_turma2b)

while True:
    nome = str(input("informe o nome do aluno:"))
    notas = float(input("informe a nota do aluno:"))
    notas_turma2b[nome]=notas
    sair=input("deseja sair(sim/não)")
    if sair != "não":
        print("fim dos alunos")
        break
soma = sum(notas_turma2b.values())
print(soma)
qtd_alunos = len(nome)
print(qtd_alunos)
media_alunos = (soma/qtd_alunos)
print(media_alunos)
print(notas)




