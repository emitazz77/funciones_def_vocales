frase = input ('Escribe una frase para contar sus vocales:')

#lower vuelva a minus la frase
#de no estar no funcionaria bien del todo
#contador se usa para contar las vocales


contador= 0

for vocal in frase.lower():
    if vocal in 'aeiou':
       contador +=1
       
print(f'la cantidad de vocales de la frase es : {contador} veces')
   
    
    
    
        
    
    