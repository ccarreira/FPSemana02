# Solicita uma frase e depois imprime um dicionario
# palavra, caracteres dessa palavra
# Quantos Orangotangos?
#{'quantos': 7, 'orangtangos': 12, '?': 1}
#


frase = input()

frase_lista = frase.split()
dicionario = {}

for i in range(len(frase_lista)):
    num_chars = 0
    palavra = frase_lista[i]
    for char in range(len(palavra)):
        char = palavra[char]
        num_chars += 1
    dicionario[palavra] = num_chars

print(dicionario)