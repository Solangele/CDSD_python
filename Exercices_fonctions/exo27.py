# Exercice 27 :
# Écrire la fonction "soustraire" qui prend en paramètre :
# - nombre a
# - nombre b
# Elle retournera un entier qui sera la soustraction de ces deux nombres.
# Exemple : soustraire(2, 1) # résultat = 1.
# De plus, lors de l'exécution, la fonction affichera "Je soustrais 2 et 1".
# Vous afficherez le résultat à l'aide de la fonction print().

def soustraire(a,b) -> int : 
    print(f"Je soustrais {a} et {b}")
    return int(a - b)

print(soustraire(5,3)) #donne 2 

soustraire2 = lambda a,b : int(a-b)
print(soustraire2(9,5)) #4