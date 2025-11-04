# Exercice 15 : jours dans le mois
# Créer une variable mois de type entier
# Affecter une valeur à la variable mois
# Afficher le nombre de jours du mois
# Si le nombre est inférieur à 1 et supérieur à 12, afficher un message d'erreur
# Saisir un numéro de mois : 3
# 31 jours

mois = int(input("Saisir un nombre entre 1 et 12 : "))
mois31 = 1,3,5,7,8,10,12
mois30 = 4,6,9,11


if mois in mois31 :
    print("Mois de 31 jours")
elif mois in mois30 :
    print("Mois de 30 jours")
elif mois  == 2:
    print("Mois de 28 jours")
else : 
    print("Ce n'est pas un nombre entre 1 et 12 !")