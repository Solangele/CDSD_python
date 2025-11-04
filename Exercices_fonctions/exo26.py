# Exercice 26 :
# Écrire une fonction qui prend en paramètre :
# - prénom
# - nom
# Elle retournera une chaîne avec le prénom et le nom séparé d'un espace,
# exemple : "John Doe".
# Vous afficherez le résultat de cette fonction à l'aide de la fonction print().

def nom_prenom(nom,prenom) : 
    print(f"{prenom} {nom}")
nom_prenom("Doe", "John")

nom_prenom2 = lambda nom,prenom : f"{prenom} {nom}"
print(nom_prenom2("Doe", "John")) #John Doe