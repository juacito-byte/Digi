palabra = input(("Di una palabra:")).lower()
comptador = {}
for l in (palabra):# el len pilla los numeros de la palabra 
    comptador[l] = comptador.get(l, 0) + 1#osea pilla cuantas letras hay y lo pone a numeros
print(comptador)#pero si lo pones vacio sin len la variable 
        #local pilla la letra
#.lower va con() al final