# Escreva o seu código aqui :-)

cadastro = str(input("cadastrar novo usuario?Para sair digite SAIR:"))

cadastro = dict()
while cadastro.upper()!= "SAIR":

    cadastro["nome"]=str(input("digite seu nome:"))
    cadastro["sexo"]=str(input("informe seu sexo:"))
    cadastro["cpf"]=input("digite seu cpf:")
    cadastro["cor"]=str(input("digite sua cor:"))
    cadastro["senha"]=input("digite sua senha:")


print(cadastro)

for chave in sorted(cadastro.keys()):
    print(f"{chave}:{cadastro[chave]}")
