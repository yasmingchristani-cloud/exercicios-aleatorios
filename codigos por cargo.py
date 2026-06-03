print ("****** Códigos por cargo ****** ")
print ("1. Enfermeiro ")
print ("2. Nutricionista ")
print ("3. Médico ")
codigo = int(input("Informe o código do cargo: "))
salario = float(input("Salário: "))
nutricionistas = 0
salNutri = 0 
medicos = 0 
cont = 1

while True:
    codigo = int(input("Informe o código do cargo: "))
    if 1<= codigo <=3:
        salario = float(input("Salário: "))
        if codigo == 2:
            nutricionistas += 1
            salNutri += salario
        elif codigo == 3:
            if salario > 4500:
                medicos += 1 
    elif codigo == 0:
        break         
    else: 
        print ("Código inválido")
    cont += 1 

print (f"Número de médicos com salário acima de R$4500,00: {medicos}")

if nutricionistas > 0:
    media = salNutri / nutricionistas
    print (f" A média do salário de nutricionistas é de {media:.2f}")
