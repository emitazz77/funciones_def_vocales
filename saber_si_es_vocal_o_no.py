#true va con T mayuscula
#False tmb
#def define la funcion
# No olvidar ' : ' dos puntos desp del if  elif  else
#if primer sentincia
#elif sentencia intermedia
#else sentencia final
#lower cambia a minis la frase


def es_vocal(letra) :
   vocales= 'aeiou'
   
   if letra.lower() in vocales :
       return True
   else:
       return False
    
letra = input('ingrese una letra ' )
    
print( es_vocal(letra))

