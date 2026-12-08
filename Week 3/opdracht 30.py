gewicht = float(input("Wat is je gewicht? "))
lengte = float(input("Wat is je lengte in meter? "))

BMI = (gewicht / lengte**2)
print(BMI)

if BMI <= 18.5:
    print("Je bent ondergewicht")
elif BMI <= 25 and BMI > 18.5:
    print("Je hebt een gezond gewicht")
elif BMI > 25:
    print("Je bent overgewicht")