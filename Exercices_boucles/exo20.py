# Exercice 20 :
# Ecrire un algorithme qui demande successivement 6 nombres à l'utilisateur, et qui lui dit ensuite quel était le plus grand parmi ces 6 nombres, sans utiliser les listes

n = 0

for i in range(6) :
    nb = int(input("Entrer un numéro : "))
    if nb > n :
        n = nb
print(f"Le plus grand nombre est : {n}")

    
