# pedra, papel e tesoura

import random
import time

opcao = ["pedra", "papel", "tesoura"]
opcao2 = ["pedra", "papel", "tesoura", "pedra", "papel", "tesoura", "pedra", "papel", "tesoura"]
pessoa = str(input("digite uma opção: pedra, papel, tesoura:").lower())
computador = random.choice(opcao)

print("o computador esta escolhendo uma opção...")
time.sleep(3)
print(computador)

if pessoa == computador:
    print("empate")

elif pessoa == "pedra" and computador == "papel":
    print("você perdeu!jogue novamente")

elif pessoa == "pedra" and computador == "tesoura":
    print("você ganhou! jogue novamente")

elif pessoa == "tesoura" and computador == "papel":
    print("você ganhou! jogue novamente")

elif pessoa == "papel" and computador == "pedra":
    print("você ganhou! jogue novamente")

elif pessoa == "tesoura" and computador == "pedra":
    print("voce perdeu! jogue novamente")

elif pessoa == "papel" and computador == "tesoura":
    print("você perdeu! jogue novamente")
