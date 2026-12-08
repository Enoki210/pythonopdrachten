leeftijd = int(input("Voer je leeftijd in"))
IDPersoon = input("Heb je een geldig id (ja/nee)")

if leeftijd <18:
    print("Je bent te jong om dit product te kopen")
if IDPersoon == "nee":
    print("Je ID is ongeldig")
if IDPersoon == "ja" and leeftijd >= 18:
    print("Je kan dit product kopen")
if IDPersoon != "nee" or "ja":
    print("Dat is geen nee of ja")