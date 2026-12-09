def conversao_celsius_para_fahrenheit(celsius):
    return(celsius * 9 / 5) + 32
print(conversao_celsius_para_fahrenheit)
celsius = float(input("digite o tempo em celsius:"))
fahrenheit = conversao_celsius_para_fahrenheit(celsius)
if fahrenheit >= 9:
    print("esta frio")
else:
    print("esta calor")


