print ("Vamos organizar de forma crescente as alturas:")
alt1 = float(input("Qual a primeira altura?   "))
alt2 = float(input("Qual a segunda altura?   "))
alt3 = float(input("Qual a última altura?   "))
maisalto = alt1
mediano = alt1
maisbaixo = alt1
if alt1>alt2 and alt1>alt3:
    maisalto = alt1
    if alt2>alt3:
        mediano = alt2
        maisbaixo = alt3
    else:
        mediano = alt3
        maisbaixo = alt2
elif alt2>alt1 and alt2>alt3:
    maisalto = alt2
    if alt1>alt3:
        mediano = alt1
        maisbaixo = alt3
    else: 
        mediano = alt3
        maisbaixo = alt1
else: 
    maisalto = alt3
    if alt1>alt2:
        mediano = alt1
        maisbaixo = alt2
    else: 
        mediano = alt2
        maisbaixo = alt1
print (f"\n A ordem é: {maisalto}m, {mediano}m, {maisbaixo}m")