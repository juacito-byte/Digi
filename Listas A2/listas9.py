list_num = [2, 7, 4, 2, 1, 6, 3, 7, 6, 10]
lista_menor_mayor =[]
#para ordenarlo tengo que saber cual es el numero mas grande y el mas pqueño

while len(list_num) > 0:
    mas_pequeño = list_num[0]#porque se hace asi es como definir una variable como no se el resultado todavia le pongo un 0
    for i in list_num:
        if i < mas_pequeño:
            mas_pequeño = i
    lista_menor_mayor.append(mas_pequeño)
    list_num.remove(mas_pequeño)

            #porque es asi es asi porquie tenemos que encontrar
            #cual es el mas pequeño fecimos por cada iteracion
            #en list num si cada iteracion es mas pequeña que la var
            #entonces i seria mas pequeño osea si en la primera 
            #iteracion es 4 mas pequeño seria 4 pero si en la segunda iteracion es 2 
            #2 < 4 dos es menor asique la i seria 2 esto re repite
            #con la misma logica pero al reves con mas grande
print(lista_menor_mayor)