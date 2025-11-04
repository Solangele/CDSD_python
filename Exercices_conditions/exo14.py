# Exercice 14 : jour de la semaine
# Créer une variable jour de type entier
# Affecter une valeur à la variable jour
# Afficher le jour de la semaine en lettre en fonction du nombre passé
# Si le nombre est inférieur à 1 et supérieur à 7, afficher un message d'erreur
# Saisir un jour de la semaine : 5
# Vendredi

jour = int(input("Saisir un chiffre entre 1 et 7 : "))

match jour :
    case 1 :
        print("Nous sommes lundi")
    case 2 :
        print("Nous sommes mardi")
    case 3 :
        print("Nous sommes mercredi")
    case 4 :
        print("Nous sommes jeudi")
    case 5 : 
        print("Nous sommes vendredi")
    case 6 : 
        print("Nous sommes samedi")
    case 7 : 
        print("Nous sommes dimanche")
    case _ :
        print("Ce n'est pas un chiffre entre 1 et 7")    