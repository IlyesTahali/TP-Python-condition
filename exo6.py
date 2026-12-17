annee = int(input("entrez une année: "))

if annee % 4 == 0 and annee % 100 != 0 :
    print("l'année est bissextile")
elif annee % 400 ==0 :
    print("l'année est bissextile (exception)")
else:
    print("l'année n'est pas bissextile")

