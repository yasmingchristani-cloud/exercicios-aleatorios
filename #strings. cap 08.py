"""Strings. cap. 08

2)
def count (letter, word):
    print (word.count(letter))
    
count ('a', 'banana')

3)
def is_palindrome(word):
    if word [::]== word [::-1]:
        return True 
    
print(is_palindrome ('cooc'))

5) 

def rotate_word (string, number):
    new_word = ''
    for letter in string: 
        if 'a' <= letter <= 'z':
            new_letter = (ord(letter) - ord('a') + number) % 26
            new_word += chr(new_letter + ord ('a'))
        elif 'A' <= letter <= 'Z':
            new_letter = (ord(letter) - ord('A') + number) % 26
            new_word += chr(new_letter + ord ('A'))
        else: 
            new_word += letter
    print (new_word)

print (rotate_word ('aaa', 3)) 

9.1)"""

fin = open ('words.txt')
line = fin.readline ()
for line in fin: 
    word = line.strip ()
    if len(word) >= 20:
        print (word)




