nome = str(input('Digite o nome do primeiro aluno: '))
nome2 = str(input('Digite o nome do segundo aluno: '))
nome3 = str(input('Digite o nome do terceiro aluno: '))
nome4 = str(input('Digite o nome do quarto aluno: '))
arquivo = open('alunos_ph.txt','a',encoding='utf-8')
arquivo.write(nome + '\n')
arquivo.write(nome2 + '\n')
arquivo.write(nome3 + '\n')
arquivo.write(nome4 + '\n')
arquivo = open('alunos_ph.txt', 'r', encoding='utf-8')
conteudo = arquivo.read()
print(conteudo.strip())
arquivo.close()

def amigos(arquivo):
    '''este codigo serve para você criar um arquivo, para adicionar nomes no arquivo como uma forma de armazenamento'''
    print(arquivo)

help(amigos)


