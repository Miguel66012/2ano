notas =[]
quantidade = (int(input("Quantas notas? ")))

for i in range (quantidade):
    x= (float(input(f"digite a nota {i+1} ")))
    notas.append(i)

media = sum(notas)/quantidade

print(notas)

print(media)

if media >= 7:
    print("Aprovado")

else:
    print("Reprovado")
