palabra = input("dime una palabra: ")
lista = palabra
aes = 0
ees= 0
ies= 0
oes = 0
ues = 0


for i in range (0,len(lista)):
    if lista[i] == "a":
        aes= aes + 1
    elif lista[i] == "e":
        ees= ees + 1
    elif lista[i] == "i":
        ies= ies + 1
    elif lista[i] == "o":
        oes= oes + 1
    elif lista[i] == "u":
        ues= ues + 1

print(f"la palabra {palabra} tiene: [A={aes}, E={ees}, I={ies}, O={oes}, U={ues}]")