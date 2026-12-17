nombre = int(input("entrez un nombre entier : "))
parite = nombre % 2
if parite == 0:
    print("le nombre est pair")
else:
    print("le nombre est impair")