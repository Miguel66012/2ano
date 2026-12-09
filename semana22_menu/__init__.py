def pontilhado(tam = 46):
     return(tam * '_')
print(pontilhado())


def cabecalho(txt):
    print(pontilhado())
    print(txt.center(46))
    print(pontilhado())

def menu(lista):
    cabecalho('menu principal')
    c=1
    for i in lista:
        print(f'{c} -{i}')
        c+=1
    print(pontilhado())
    opc = int(input('escolha sua opção:\33[1;32m cardapio\33[0m: '))
    match opc:
        case 1:
            print('muzzarela')
        case 2:
            print('atum')
        case 3:
            print('portuguesa')
        case 4:
            print('frango')
        case _:
            print('não existe essa opção')
    return opc

def entrada_int(msg):
    while True:
        try:
            entrada = int(input(msg))
        except(ValueError,TypeError):
            print('ops-entrada invalida')
            continue
    else:
        return entrada

