mulheres = 0 
homensmais18 = 0 
while True:
    idade = int(input("Idade:  "))
    if idade <= 0:
        break
    genero = str(input("Gênero (M para mulher ou H para homem): "))
    if genero == "M" or genero == "m":
        mulheres += 1 
    elif genero == "H" or genero == "h":
        if idade > 18 :
            homensmais18 += 1 
    else: 
        print ("Digite uma letra válida (M ou H) ")
print (f"Total de homens acima de 18 anos: {homensmais18} ")
print (f"Total de mulheres: {mulheres} ")