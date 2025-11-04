# la boucle for 
# for i in range(5) :
#     print(f"Itération numéro : {i}")
# Iteration numéro : 0
# Iteration numéro : 1
# Iteration numéro : 2
# Iteration numéro : 3
# Iteration numéro : 4

# for i in range(2,5) :
#     print(f"Itération numéro : {i}")
# Itération numéro : 2
# Itération numéro : 3
# Itération numéro : 4

# for i in range(2,10,2) : # (start, stop, step)
#     print(f"Itération numéro : {i}")
# Itération numéro : 2
# Itération numéro : 4
# Itération numéro : 6
# Itération numéro : 8

# la boucle while 
# compteur = 0
# while compteur < 5 :
#     print(f"Compteur : {compteur}")
#     compteur += 1
# Compteur : 0
# Compteur : 1
# Compteur : 2
# Compteur : 3
# Compteur : 4 
# # si on met l'incrémentation avant le commentaire on aura le 5 également


# le break
# for i in range(10) :
#     if i == 5 :
#         break
#     print(f"i = {i}")
# i = 0
# i = 1
# i = 2
# i = 3
# i = 4

# le continue
# for i in range(10) :
#     if i % 2 == 0 :
#         continue # le continue renvoi au début de la boucle. Donc si la condition est respectée, il repart au débu. Donc seul les num impairs seront affichés
#     print(f"Nombre impair : {i}")
# Nombre impair : 1
# Nombre impair : 3
# Nombre impair : 5
# Nombre impair : 7
# Nombre impair : 9

#utilisation d'une boucle avec else
# for i in range(3):
#     print(f"Essai {i}")
#     if i == 1 :
#         break
# else : 
#     print("Ce message ne s'affichera pas") #le else va permettre de voir s'il y a un soucis dans la boucle, le message n'est pas censé s'afficher

# boucles imbriquées
# for i in range(3) :
#     for j in range(2) :
#         print(f"i = {i}, j = {j}") 
# i = 0, j = 0
# i = 0, j = 1
# i = 1, j = 0
# i = 1, j = 1
# i = 2, j = 0
# i = 2, j = 1

# boucle avec liste
# elements = ["Voiture", "Vélo", "Métro"]
# for i in elements :
#     print(f"Element : {i}")
# Element : Voiture
# Element : Vélo
# Element : Métro

# mot = "Bonjour"
# for i in mot : 
#     print(f"Lettre : {i}")
# Lettre : B
# Lettre : o
# Lettre : n
# Lettre : j
# Lettre : o
# Lettre : u
# Lettre : r