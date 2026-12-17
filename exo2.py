temp1 = int(input("entrez une température en °C : "))
temp2 = int(input("entrez une deuxième température en °C : "))
temp3 = int(input("entrez une troisième température en °C : "))
if temp1 > temp2 and temp1 > temp3:
    print(f"la température la plus élevée est {temp1} (1)")
elif temp2 > temp1 and temp2 > temp3:
    print(f"la température la plus élevée est {temp2} (2)")
elif temp3 > temp1 and temp3 > temp2:
    print(f"la température la plus élevée est {temp3}(3)")
