# Exercice 22 :
# Nous devons écrire un algorithme qui demande à l'utilisateur de
# saisir un nombre compris entre 1 et 3, et qui répète cette demande
# tant que la réponse de l'utilisateur n'est pas valide.

n = int(input("Enter un chiffre entre 1 et 3 : "))

while n < 1 or n > 3 : 
    n = int(input("Enter un chiffre entre 1 et 3 : "))
    # if  1 > n < 3 : 
    
print("Vous avez un nombre entre 1 et 3")


# autre solution :
# while not(1 <= n <= 3) :
#     print("Saisie invalide. Veuillez recommencer !")
#     n = int(input("Enter un chiffre entre 1 et 3 : "))

# autre solution avec une boucle infinie : 
# while True :
#     n = int(input("Enter un chiffre entre 1 et 3 : "))
#     if 1 <= n <= 3 :
#         break
#     print("Saisie invalide. Veuillez recommencer !")