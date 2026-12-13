paisusuario = input("Dime un pais:").strip().title()
capital_pais = {"Espanya": "Madrid", "França": "París", "Itàlia": "Roma"} 

for pais, capital in capital_pais.items():
    if paisusuario == pais:
        print(f"su capital es {capital}")
    else:
       print("No tengo ese pais")

print(capital_pais.get(paisusuario, "No tengo ese pais"))