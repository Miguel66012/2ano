arquivo = open('amigos.txt','r',encoding='utf-8')
conteudo = arquivo.read()
print(conteudo)
arquivo.close()


with open('amigos.txt' ,'r',encoding='utf-8')as arquivo:
    conteudo = arquivo.read()
    print(conteudo)
