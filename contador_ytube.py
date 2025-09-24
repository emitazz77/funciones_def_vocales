#contador simbolos   

cadena = input ('Ingrese frase  ')
#n funciona como la letra a contar
n= input('ingrese caracter a contar   ')
# j es el contador q necesita empezar en cero
j=0

for i in cadena:
    if n== i:
        j= j+1
print(f'el caracter {n} se encuentra {j} veces')                                                                                                        