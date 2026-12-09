def mostrar ():

    sabores = [
        '1-muzarela',
        '2-frango',
        '3-lombo',
        '4-brocolis'
    ]
    print(sabores)

    valor = int(input('digite um sabor'))
    match valor:
        case 1:
            print('voce escolheu muzarela')
        case 2:
            print('voce escolheu frango')
        case 3:
            print('voce escolheu lombo')
        case 4:
            print('voce escolheu brocolis')

        case _ :
            print('nao existe essa opção')