# Écrire un programme, qui, à partir de la saisie d'un nom et prénom, affiche le message suivant :

# Bonjour Mr. Ou Mme. {Prénom} {Nom}

Prenom = input("Saisir votre prénom : ") 
Nom = input("Saisir votre nom : ")

print(f"Bonjour Mr. ou Mme. {Prenom} {Nom}")

#méthode .capitalize() permet de mettre la première lettre en majuscule