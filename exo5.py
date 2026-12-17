temperature = int(input("entrez la temperature de la salle en °C: "))
humidite = int(input("entrez l'humidité de la salle en % : "))
if 19 <= temperature <= 24 and 40 <= humidite <= 60 :
    print("la salle est confortable")
elif (temperature < 19 or temperature > 24) and 40 <= humidite <= 60 :
    print("la température n'est pas adéquate ")
elif 19 <= temperature <= 24 and (humidite < 40 or humidite > 60):
    print("l'humidité n'est pas bonne")
elif (temperature < 19 or temperature > 24) and (humidite < 40 or humidite > 60):
    print("ni l'humidite ni la température sont adéquates")