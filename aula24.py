# quanto tempo ele perde de vida por dia fumando

cigarrosdia= int(input("informe quantos cigarros ele fuma por dia:"))
anosfumados= int(input("informe a quantidade de anos que voce fumou:"))

redução_minutos = (anosfumados * 365) * (cigarrosdia * 10)

# um dia tem 24 horas * 60 minutos

redução_dias = (redução_minutos /(24*60))

print(f"a redução de vida dias foi {redução_dias:.2f} e em minutos foi {redução_minutos:.2f}")
