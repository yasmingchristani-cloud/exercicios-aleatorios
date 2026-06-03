print("CALCULADORA DE GRANDEZAS ELÉTRICAS")
print("1. Tensão (em Volts)")
print("2. Resistência (em Ohm)")
print("3. Corrente (em Ampére)")
op = int(input("Qual grandeza deseja calcular? "))
if op < 1 or op > 3:
    print ("Operação inválida")
elif op == 1:
    r=float(input ("Qual o valor da resistência (em Ohn)? "))
    i=float(input ("Qual o valor da corrente (em Ampére)? "))
    u=r * i 
    print (f"A tensão é de {u} Volts ")
elif op == 2:
    u=float(input ("Qual a tensão (em Volts)? "))
    i=float (input("Qual a corrente (em Ampére)? "))
    r=u / i
    print (f"A resistência é de {r} Ohm")
else:
    u=float(input ("Qual a tensão (em Volts)? "))
    r=float(input ("Qual o valor da resistência (em Ohn)? "))
    i= u / r
    print (f"A corrente é de {i} Ampere")
