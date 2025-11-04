import math

# Exercice 9 : volume d'un cercle
# Créer un programme qui permet de calculer le volume d'un cône
# La formule est la suivante : 1/3 × π × r² × h
# Saisir un rayon : 4
# Saisir une hauteur : 7

rayon = 4
hauteur = 7

pi = math.pi
volume =round((1/3) * pi * (math.pow(rayon,2)) * hauteur) 

print(volume)
# Le volume du cône est d'environ : 117cm3

