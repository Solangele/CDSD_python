# Exercice 18 : Etat de l'eau
# Définir une variable température
# Affecter une valeur à la variable temperature
# Selon la température, affiche l'état de l'eau :
# SOLIDE : température inférieure à 0°C
# LIQUIDE : température entre 0 et 100°C
# GAZEUX : température supérieure à 100°C
# Saisir une température : 5
# > LIQUIDE
# Saisir une température : -3
# > SOLIDE
# Bonus : Réaliser cet exercice en utilisant uniquement des terniaires.

temperature = int(input("Saisir une température : "))

if temperature < 0 :
    print("C'est solide")
elif temperature > 100 :
    print("C'est gazeux")
else :
    print("C'est liquide")

# en ternaire : 
temperature2 = "Solide" if temperature < 0  else "Gazeux" if temperature > 100 else "Liquide"
print(temperature2)

#autre possibilité pour mettre "température" entre les deux mesures
if 0 <= temperature <= 100 :
    print("Liquide")
elif temperature > 100 :
    print("Gazeux")
else :
    print("Solide")



