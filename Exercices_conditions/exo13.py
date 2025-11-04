# Exercice 13 : voyelle ou consonne
# Créer une variable caractere
# Affecter une valeur à la variable caractere
# A l'aide des structures conditionnelles, déterminer si le caractère est une consonne ou une voyelle
# Saisir un caractère : c
# Le caractère saisi est une consonne

voyelles = "aeiouy"
caractere = input("Saisir une lettre : ") #pas de str sinon caractère spéciaux autorisés

caractere2 = input("Saisir un caractère : ").lower() #afin d'éviter la casse de majuscule ou minuscule

# alphabet = "C'est une voyelle" if caractere in voyelles else "C'est une consonne"
# print(alphabet)

print("C'est une voyelle") if input("Saisir un caractère : ").lower() in "aeiouy" else "C'est une consonne"


