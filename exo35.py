# Exercice 35 :
# Écrire un programme qui utilise une fonction retournant, à partir de deux nombres envoyés en paramètres :
# - La somme des deux nombres
# - La différence des deux nombres
# - Le quotient des deux nombres 
# - Le produit des deux nombres
#
# La fonction prendra donc deux nombres en entrée et renverra les 4 résultats : somme, différence, quotient et produit.
#
# Ensuite, vous testerez cette fonction dans un programme console qui :
# 1. Demande à l'utilisateur de saisir deux valeurs.
# 2. Utilise la fonction pour calculer les 4 résultats.
# 3. Affiche ces résultats à l'utilisateur dans la console.

def calculs () : 
    a = int(input("Saisissez un premier nombre : "))
    b = int(input("Saisissez un deuxième nombre : "))

    print(f"La somme des deux nombres est égale à : ", a + b)
    print(f"La différence des deux nombres est égale à : ", a - b)
    print(f"Le quotient des deux nombres est égale à : ", a / b)
    print(f"Le produit des deux nombres est égale à : ", a * b)

calculs()