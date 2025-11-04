# Saisir une chaine et la stocker dans une variable
# Effectuer les traitements suivants :
# Afficher la chaîne en minuscule
# Afficher la première lettre de chaque mot en majuscule
# Saisir une chaîne : CoMMenT çA vA ?
# En minuscule : comment ça va ?
# En majuscule : Salut Comment Ça Va ?
# Il peut être utile de chercher en ligne les méthodes lower, upper, capitalize et/ou title pour forcer la casse.

var = "CoMMenT çA vA ?"
var_min = var.lower()
print(var_min) #comment ça va ?

var_maj = var.upper()
print(var_maj) #COMMENT CA VA ?

var_maj_prem_let = var.title()
print(var_maj_prem_let) #Comment Ca Va ?

var_capitalize = var.capitalize()
print(var_capitalize) #Comment ça va ?

phrase = input("saisir une phrase : ")
print("En minuscule : ", phrase.lower())
print("En majuscule sur la première lettre : ", phrase.title())
