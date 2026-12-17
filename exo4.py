batterie = int(input("entrez votre pourcentage de batterie : "))
if 100 > batterie >= 80 :
    print("pleine")
elif 30 <= batterie < 80 :
    print("moyenne")
elif  10 <= batterie < 30 :
    print("faible")
elif batterie < 10 :
    print("critique")
else :
    print("valeur invalide")