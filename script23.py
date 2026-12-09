import random

def jogo_adivinha():
    jogo = random.randint(1, 20)
    tentativas = 0


    while True:
        chute = int(input('Digite um numero entre 1 e 20: '))
        if chute == jogo:
            print('voce acertou')

        elif jogo > chute :
            print('o numero é maior')
        else:
            print('o numero é menor')

jogo_adivinha()









