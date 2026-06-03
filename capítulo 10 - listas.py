"""capítulo 10 -LISTAS 
10.1) Escreva uma função chamada nested_sum que receba uma lista de listas de números
inteiros e adicione os elementos de todas as listas aninhadas:
   

def nested_sum (t):
    soma = 0 
    for sublista in t: 
        for item in sublista:
            soma += item 
    print (soma)
    
t = [[1, 2], [3], [4, 5, 6]]
nested_sum(t)  

10.02 ) Escreva uma função chamada cumsum que receba uma lista de números e retorne a soma
cumulativa; isto é, uma nova lista onde o i-ésimo elemento é a soma dos primeiros i+1
elementos da lista original:


def cumsum (n):
    cumlist =  []
    soma = 0 
    for item in n: 
        soma += item
        cumlist.append(soma)
    print (cumlist)

t = [1, 2, 3]
cumsum(t)

10.03) Escreva uma função chamada middle que receba uma lista e retorne uma nova lista com
todos os elementos originais, exceto os primeiros e os últimos elementos:



def middle (l): 
    middle_list = [] 
    del l [0]
    del l [-1]
    for item in l: 
        middle_list.append (item)
    print (middle_list)
    
y = [1, 2, 2, 2, 3]
middle (y)

10.04) Escreva uma função chamada chop que tome uma lista alterando-a para remover o
primeiro e o último elementos, e retorne None:


def chop (l): 
    del l [0]
    del l [-1]
    print (l)
    
y = [1, 2, 2, 2, 3]
chop (y)

10.05) Escreva uma função chamada is_sorted que tome uma lista como parâmetro e retorne True
se a lista estiver classificada em ordem ascendente, e False se não for o caso:


def is_sorted (l):
    if l == sorted(l):
        return True 
    return False

t = [1,2,3,4]
y = [4,5,2,1]

print (is_sorted(y))

10.06) Duas palavras são anagramas se você puder soletrar uma rearranjando as letras da outra.
Escreva uma função chamada is_anagram que tome duas strings e retorne True se forem
anagramas.


def is_anagram (word1, word2):
    if len(word1) != len (word2): 
        return False
    l1 = sorted(word1)
    l2 = sorted(word2)
    if l1 != l2: 
        return False 
    return True 
    
print (is_anagram('amor', 'roma'))

10.07) Escreva uma função chamada has_duplicates que tome uma lista e retorne True se houver
algum elemento que apareça mais de uma vez. Ela não deve modificar a lista original: 


def has_duplicate (l):
    copy = l [:]
    if len(copy) != len(set(copy)): 
        return True
    return False

k = [1,2,3]
print (has_duplicate(k))

10.08) Se há 23 alunos na sua sala, quais são as chances de dois deles fazerem aniversário no
mesmo dia? Você pode estimar esta probabilidade gerando amostras aleatórias de 23 dias
de aniversário e verificando as correspondências:



from random import randint
def make_birth (n): 
    birthdays = []
    for i in range (n): 
        birthdays.append(randint(1,365))
    return birthdays

def has_duplicate (l):
    copy = l [:]
    if len(copy) != len(set(copy)): 
        return True
    return False

def check_duplicates (i, n): 
    matches, no_matches = 0, 0
    for item in range (i):
        x = make_birth (n)
        if has_duplicate (x): 
            matches += 1 
        else: 
            no_matches += 1 
    print (matches, no_matches)
    
check_duplicates(100, 23)


10.09) Escreva uma função que leia o arquivo words.txt e construa uma lista com um elemento
por palavra. Escreva duas versões desta função, uma usando o método append e outra
usando a expressão t = t + [x]. Qual leva mais tempo para ser executada? Por quê?
     
def make_list ():
    fin = open('words.txt')
    l = []
    for item in fin: 
        l.append(item.strip())
    print (l)




10.10) Escreva uma função chamada in_bisect que receba uma lista ordenada, um valor-alvo e
devolva o índice do valor na lista se ele estiver lá, ou None se não estiver:

"""
def make_list ():
    fin = open('words.txt')
    l = []
    for item in fin: 
        l.append(item.strip())
    
def in_bisect (make_list, word): 
    if word in l: 
        print (lista [word])
        
in_bisect (l,'zymurgy')    
    
        