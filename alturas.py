altura = float(input("Altura: "))
menorAltura = altura
maiorAltura = altura
somaAlturas = 0 
somaAlturas += altura
cont = 1

while True:
    
    altura = float(input("Altura: "))
    if altura < 0:
        break
    if altura > maiorAltura:
        maiorAltura = altura
    elif altura < menorAltura:
        menorAltura = altura
        
    cont += 1 
    somaAlturas += altura
    
print (f"{maiorAltura}m é a maior altura informada. ")
print (f"{menorAltura}m é a menor altura informada. ")
media = somaAlturas / cont
print (f"A média das alturas informadas é de {media:.2f}m")
    