list_num = [2, 7, 4, 2, 1, 6, 3, 7, 6, 10]

numero = int(input("Dime un numero: "))
esta = False
for i in list_num:
    if numero == i:
        esta = True
        break
    else:
        esta = False

if esta == True:
     print("el numero que dices esta en la lista")
else:
    print("el numero que has puesto no esta en la lista")