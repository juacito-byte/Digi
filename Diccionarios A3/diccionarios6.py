frase = input(("Di una frase:")).lower().split()
comptador = {}
for p in (frase):
    comptador[p.strip(".,;:!?")] = comptador.get(p, 0) + 1
print(comptador)