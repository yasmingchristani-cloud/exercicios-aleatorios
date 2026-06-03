""" 12 - Tuplas

* escreva uma função chamada sumall que receba qualquer número de argumentos e retorne a soma deles: 


def sumall (*n): 
    print (sum(n))

sumall (1,6,8,9)

1) Escreva uma função chamada most_frequent que receba uma string e exiba as letras em
ordem decrescente de frequência."""

def most_frequent (string):
    frequency = {} 
    for letter in string: 
        if letter.isalpha(): 
            letter = letter.lower ()
            frequency[letter] = frequency.get (letter, 0) + 1           