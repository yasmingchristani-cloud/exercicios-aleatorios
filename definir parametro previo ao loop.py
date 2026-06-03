soma = 0 
med = input("Medicamento: ")
preco = float(input("Valor:"))

medbarato = med
precomenor = preco
soma += preco

for cont in range (4): 
    med = input("Medicamento: ") 
    preco = float(input("Valor:"))
    if preco < precomenor:
        precomenor = preco
        medbarato = med
        soma += preco
        
media = soma / 5

print (f"{medbarato} é o medicamento mais barato, ele custa {precomenor} ")
print (f"A média dos preços é de {media}")

 