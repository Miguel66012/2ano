# verificando se uma pessoa pode doar sangue

nome= input(" informe seu nome:")
idade = float(input("informe sua idade:"))
peso = float(input("informe  seu peso (Kg):"))

if idade >= 18 and idade<= 69 and peso > 50:
    print(f"{nome}, você pode doar sangue.")
else:
    print(f"{nome}, você não pode doar sangue.")

