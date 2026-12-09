vendas = [
    [1200,1500,1100],
    [1000,1300,1400],
    [900,1700,1600]
]

print(vendas)
print(f'as vendas do vendedor 1 foram {vendas[0][1]}')
print(f'as vendas do vendedor 2 foram {vendas[1][0]}')
print(f'as vendas do vendedor 3 foram {vendas[2][2]}')

for i in range(len(vendas)):
    print(i)
    print(f'o vendedor {i+1} vende estes valores nos meses {vendas[i]}')
    for mes in range(len(vendas[i])):
        print(vendas[i][mes], end=' R$ ')

#soma
for i in range(len(vendas)):
    total = 0
    for mes in range(len(vendas[i])):
        total += vendas[i][mes]
        print(f'o total de venda do vendedor {i+1} é no valor de R${total}')

def cadastro():
    nome = str(input('digite seu nome:'))
    idade = int(input('digite sua idade:'))
    print(f'o nome do aluo é {nome} e sua idade é {idade}')
    while nome !='sair':
        cadastro()