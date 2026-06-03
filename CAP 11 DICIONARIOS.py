""" cap 11 - dicionários

USANDO GET PARA REESCREVER HISTORIOGRAM:

def histogram (s):
    d = dict()
    for c in s: 
        d[c] = 1 + d.get(c, 0) 
    return d
        
print (histogram ('accatu'))        
   
   
10.10)Write a function called in_bisect that takes a sorted list and a target value and returns True 
if the word is in the list and False if it’s not.

def is_bisect (word, l): 
    #corta listas na metade até encontrar a palavra que você está buscando 
    mp = len(l) // 2
    if len(l) == 0:
        return False
    if l[mp] == word: 
        return True 
    elif word < l[mp]: #se a palavra está antes do ponto central
        return is_bisect (word, l[ : mp]) #retorne a função com a lista do início até o ponto central
    else: #se não está antes do ponto central
        return is_bisect (word, l[mp + 1 : ]) #retorne a função com a lista a partir do item seguinte ao 
    #ponto central até seu  fim 
    
def has_inverse_pair (word, l): 
    reverse_word = word [ : : -1]
    if is_bisect (reverse_word, l): #se a palavra ao contrário está na lista (sendo buscado pelo is_bisect)
        return True 
    return False

def all_pairs (l): 
    reverse_pairs = [] #cria lista para adicionar os pares de palavras reversas 
    for word in l: 
        if has_inverse_pair (word,l):
            reverse_pairs.append([word, word[ : : -1]])
    return reverse_pairs

 
11.01) Write a function that reads the words in words.txt and stores them as keys in a dictionary. It doesn’t matter what the values are. 
Then you can use the in operator as a fast way to check whether a string is in the dictionary.

def make_list (): 
    fin = open('words.txt')
    l = [] 
    for line in fin: 
        l.append(line.strip())
    return l
def make_dict (l): 
    d = dict ()
    for word in l: 
        d[word] = d.get (word, "")
    return d

lista = make_list()
dicionario = make_dict(lista)
print(dicionario)

11.02) Read the documentation of the dictionary method setdefault and use it to write a 
more concise version of invert_dict. 

def invert_dict(d):
    inverse = dict()
    for key in d:
        val = d[key]
        inverse.setdefault(val, []).append(key)
    return inverse

11.04) Se fez o Exercício 10.7, você já tem uma função chamada has_duplicates, que recebe uma
lista como parâmetro e retorna True se houver algum objeto que aparece mais de uma vez
na lista. 
def has_duplicate (l):
    copy = l [:]
    if len(copy) != len(set(copy)): 
        return True
    return False 
    
"""
def has_duplicate (l):
    copy = dict()        
    for key in l:
        if key not in copy: 
            copy[key] = 1 
        else: 
            return True 

11.05) Escreva um programa que leia uma lista de palavras e encontre todos os pares
rotacionados.


    


    


    

