palabra = input("dime una palabra: ")

palabra_reves= palabra[::-1]
if palabra == palabra_reves:
    print(f"la palabra {palabra} es un palindromo")
else:
    print(f"la palabra {palabra} no es un palindromo")