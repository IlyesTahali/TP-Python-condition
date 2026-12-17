temperature = int(input("entrez une température en °C : "))
if temperature <= 0 :
    print("gel")
elif 0 < temperature <= 25 :
    print("normal")
elif 25 < temperature <= 35 :
    print("chaud")
elif temperature > 35 :
    print("canicule")