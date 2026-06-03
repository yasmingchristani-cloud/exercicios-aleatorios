"""
9.1) impressão de palavras com mais de 20 caracters:

fin = open ('words.txt')
line = fin.readline ()
for line in fin: 
    word = line.strip ()
    if len(word) >= 20:
        print (word)
        
        
9.2) 
a) função que retorne True se palavra dada não tiver 'e':
b) que imprima palavras que não têm 'e' da sessão anterior 

def has_no_e  (word):
    if 'e' in word:
        return False
    return True
    
fin = open ('words.txt')
line = fin.readline ()
no_e = 0 
i = 0
for line in fin: 
    word = line.strip ()
    if has_no_e (word):
        print (word)
        no_e += 1 
print (no_e)  
    

9.3) 
a) função que receba uma palavra e uma série de letras proibidas e retorne True se não tiver.
b) usuário digita uma série de letras proibidas e o rograma imprima o número de palavras que não tem nenhuma delas. 

def avoids (forb, word): 
    for char in forb:
        if char in word: 
            return True 
    return False

fin = open ('words.txt')
tally = 0 
for line in fin:
    tally += 1
avoids_tally = tally
forb = input ("Quais são os caracters proibidos na palavra?")
for line in fin:
    if avoids (forb, line.strip()):
        avoids_tally -= 1 
print(avoids_tally)

9.4 e 9.5) uses_only com palavra e série de letras que retorne True se usa todas as letras obrigatórias.

    
def uses_only (word, string):
    i = 0 
    for char in string: 
        if char not in word: 
            return False
    return True 

print(uses_only ('uvinha', 'uva'))

9.6) is_abecedarian que receba palavra e retorne True se as letras de uma palavra estiverem em ordem alfabética. 



def is_abecedarian (word):
    i = 0 
    while i < len(word) - 1: 
        if word[i] <= word[i+1]:
            i += 1
        else: 
            return False 
    return True 

9.7)
def is_t_consecutive (w):
    i=0 
    while i < len(w) - 5: 
        if w[i] == w[i+1] and w[i+2] == w[i+3] and w[i+4] == w[i+5]:
            return True 
        i += 1
    return False 
fin = open ('words.txt')
for line in fin: 
    word = line.strip()
    if is_t_consecutive (word): 
        print (word)

9.8) 

    
    """
def is_palindrome (word):
    i = [0] 
    j = [5:-1]
    for i in range ():
        while i < j: 
            if i != j:  
                return False 
            i += 1 
            j -= 1
            return True 
            
            
print ( is_palindrome ('523325'))       