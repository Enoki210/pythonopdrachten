leeftijd = int(input("Hoe oud ben je? "))

if leeftijd < 13:
    print("Je bent een kind")
elif leeftijd >= 13 and leeftijd <= 17:
    print("Je bent een tiener")
elif leeftijd >= 18:
    print("Je bent een volwassene")