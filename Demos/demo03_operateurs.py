import math  # as mon_module_math : alias pour changer le nom (normalement pour un nom plus court), voir ligne 9

print(5/3) #division classique
print(5//3) #division entière, pas de virgule
print(10%3) # 1 : reste de la division, modulo
print(2 ** 10) #puissance 10

print(pow(4,2)) # 4 puissance 2 (pareil que **)
#print(mon_module_math.pow(4,2)) # carré du module math (idem que précédent)

#module math
var = 0.9999999
print(math.ceil(var)) #1
print(round(var)) #1
print(math.floor(var)) #0
print(round(1.4)) #1
print(round(1.5)) #2

print(math.pi) #affiche la valeur de pi 3.141592653589793
#on peut ajouter un from math import pi (tout en haut) et du coup : 
#print(pi)

#Les comparaisons renvoient un type booléen
print(4 < 5) # True
print(5 > 4) # True
print(5 >= 5) # True
print(5 <= 5) # True
print(5 == 5) # True
print(5 != 5) # False

#Les opérateurs logiques
print((25 >5) and (125 != 2)) # True -- Et
print((25 > 5) & (125 != 2)) # True -- Et également

print((25 > 50) or (125 != 2)) # True -- ou
print((25 > 50) | (125 != 2)) # True -- ou également

print((25 > 50) ^ (125 != 2)) # True -- ou exclusif

print(not True) # False





