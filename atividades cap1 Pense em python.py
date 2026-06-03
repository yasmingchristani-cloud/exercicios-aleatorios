segundo = 1
minuto = 60 * segundo 
resposta1 = 42 * minuto + 42 * segundo
emhoras = resposta1 / 3600
emminutos = resposta1 / 60
print (f"Segundos totais: {resposta1}")

km = 1
milha = 1.61 * km
resposta2 = 10 * km / milha
print (f"Milhas totais: {resposta2}")


#ppm = tempo por milha em minutos 
ppm = emminutos / resposta2
print (f" o passo médio é de {ppm} passos por minuto")
# vm = distancia / tempo 
vm = resposta2/ emhoras
print (f" a velocidade média é de {vm} milhas por segundo")