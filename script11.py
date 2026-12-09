def idade_em_anos():
    """
     nascimento = ano que nasceu
     ano = ano atual
     idade = sua idade
    """

# codigo
    nascimento = int(input("Qual o ano de nascimento?:"))
    ano_atual = int(input("Qual o ano atual?:"))
    print(f'sua idade em anos: {ano_atual-nascimento} anos')

help(idade_em_anos)
idade_em_anos()





