abecedario =  ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'ñ', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
contador = 1
for i in range (0,len(abecedario)):
    
    if contador % 3 == 0:
        abecedario[i] = None
    contador = contador + 1

print (abecedario)