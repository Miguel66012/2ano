notas =[
    [7, 8, 6],
    [5, 9, 7],
    [8, 6, 10]
     ]

print(notas[1][1])

for x in range(len(notas)):
    print(notas[x])
    for y in range(len(notas[x])):
        print(notas[x][y])


soma = 0

for x in range(len(notas)):
    for y in range(len(notas[x])):
        soma += notas[x][y]
        print(notas[x][y])
print("Soma total:", soma)
