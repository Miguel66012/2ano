nome = str(input('Digite seu nome: '))
nome2 = str(input('Digite seu nome: '))
nome3 = str(input('Digite seu nome: '))
nome4 = str(input('Digite seu nome: '))

arquivo = open('arquivo.txt','a', encoding='utf-8')
arquivo.write(nome + '\n')
arquivo.write(nome2 + '\n')
arquivo.write(nome3 + '\n')
arquivo.write(nome4 + '\n')

with open('arquivo.txt','r', encoding= 'utf-8') as arquivo:
    conteudo = arquivo.read()
    print(conteudo.strip())

def amigos(arquivo):
    '''teste'''
    print(arquivo)

help(amigos)