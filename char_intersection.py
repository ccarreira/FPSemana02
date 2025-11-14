"""
solicita duas palavras e em seguida imºrime a intersecao dos caracteres presentes nas palavras
por ordem alfabetica, maiusculas e minusculas sao caracteres diferentes
Utilize a logica de sets

Orangotangos
Ornitorrinco

nOort

"""

palavra1 = input()
palavra2 = input()

letras_em_comum = set()
letras_em_comum_print = ""
_lista_chars = set()
_lista_chars2 = set()
last_char = ""

for char in range(len(palavra1)):
    _lista_chars.add(palavra1[char])

for char in range(len(palavra2)):
    _lista_chars2.add(palavra2[char])

#letras em comum
for char in _lista_chars:
    if char in _lista_chars2:
        letras_em_comum.add(char)



# Faz string
for char in letras_em_comum:
    if char < last_char:
        last_char = char

letras_em_comum_print += char


"""        
for char in letras_em_comum:
        letras_em_comum_print += char
"""      

    
print(letras_em_comum_print)

