conteudo = '''produto,categoria,valor
    Notebook,Eletronico,3200.00
    Caderno,Papelaria,15.50
    Smartphone,Eletronico,1800.00
    Caneta,Papelaria,3.00
    Tablet,Eletronico,950.00
    Mochila,Acessorio,189.90
    Fone de Ouvido,Eletronico,299.00
'''

with open("vendas.csv",'w',encoding='utf-8') as f:
    f.write(conteudo)
print("arquivo criado com sucesso")

total_vendas = 0
with open("VENDAS.csv",'r',encoding='utf-8')as f:
    next(f) # pula o cabeçalho
    for linha in f:
        linha = linha.strip()
        if not linha:
            continue
        total_vendas += 1
        print(f'Total de vendas: {total_vendas}')

print('produtos eletronicos:')
with open('vendas.csv', 'r',encoding='utf-8')as f:
    next(f) #pula o cabeçalho
    for linha in f:
        linha = linha.strip()
        if not linha:
            continue
        campos = linha.split(',')
        produto = campos[0]
        categoria = campos[1]
        if categoria =='eletronico':
            print(f'- {produto}')

total = 0.0
with open('vendas.csv', 'r',encoding='utf-8')as f:
    next(f) #pula o cabeçalho
    for linha in f:
        linha = linha.strip()
        if not linha:
            continue
        campos = linha.split(',')
        valor = float(campos[2])
        total += valor
        print(f'total arrecadado:R${total:.2f}')

with open('resultado.txt', 'w',encoding='utf-8')as arquivo_saida:
    arquivo_saida.write(f'total arrecadado:R${total:.2f}')
    print('resultado salvo em resultado.txt')