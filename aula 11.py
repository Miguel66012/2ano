#Calcule o imc

peso = float(input("entre com o seu peso"))
altura = float(input("entre com a sua altura"))
imc = peso/(altura**2)

if imc >30:
    print("está obeso")

elif imc <=25.0<29.9:
    print("mostra-se acima do peso")

elif imc <=18.5<24.9:
    print("peso ideal")

else:
    print("abaixo do peso")
