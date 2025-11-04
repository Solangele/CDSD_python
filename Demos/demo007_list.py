#déclaration d'une liste
fruits = ["Pomme", "Banane", "Orange", "Mangue", "Ananas"]

#Les listes sont indexées, chaque élément porte un numéro. L'index démarre à 0

#Accès aux éléments : 
print(fruits) #['Pomme', 'Banane', 'Orange', 'Mangue', 'Ananas']
print(fruits[0]) #premier élément Pomme
print(fruits[2]) #troisième élément Orange
#print(fruits[99]) va donner une erreur Ananas

print(fruits[-1]) #premier en partant de la fin, l'index démarre à -1 et non à zéro quand on démarre de la fin

fruits[1] = "Fraise" #le deuxième Banane élément va être remplacé par fraise
print(fruits) #['Pomme', 'Fraise', 'Orange', 'Mangue', 'Ananas']

#Ajout d'éléments
fruits.append("Cerise")
print(fruits) # ['Pomme', 'Fraise', 'Orange', 'Mangue', 'Ananas', 'Cerise']
fruits.insert(2, "Kiwi") #['Pomme', 'Fraise', 'Kiwi', 'Orange', 'Mangue', 'Ananas', 'Cerise']
print(fruits)


#supprimer
fruits.remove("Mangue")
print(fruits) #['Pomme', 'Fraise', 'Kiwi', 'Orange', 'Ananas', 'Cerise']
dernier_fruit = fruits.pop()
print(fruits) #['Pomme', 'Fraise', 'Kiwi', 'Orange', 'Ananas']

#Extend
autres_fruits = ["Framboise", "Myrtille"]
print(autres_fruits) #['Framboise', 'Myrtille']
fruits.extend(autres_fruits)
print(fruits) #['Pomme', 'Fraise', 'Kiwi', 'Orange', 'Ananas', 'Framboise', 'Myrtille']


#count
fruits.append("Pomme")
print(fruits) # ['Pomme', 'Fraise', 'Kiwi', 'Orange', 'Ananas', 'Framboise', 'Myrtille', 'Pomme'] 
nombre_de_pommes = fruits.count("Pomme")
print(nombre_de_pommes) # 2


# Extraction d'une sous-liste
print(fruits[1:4]) #['Fraise', 'Kiwi', 'Orange']
print(fruits[:3]) #['Pomme', 'Fraise', 'Kiwi']
print(fruits[::2]) #['Pomme', 'Kiwi', 'Ananas', 'Myrtille']


#Liste avec éléments de différents types
ma_liste = [
    1,
    2,
    3,
    'test',
    True,
    ['a', True, 25]
]

# je veux le premier element de ma_liste
print(ma_liste[0])

# je veux recuperer le numero 25 contenu dans ma seconde liste
print(ma_liste[5][2])

ma_liste = [1, 4, 5, 2, 3]
ma_liste.sort()
print(ma_liste)
ma_liste.sort(reverse=True)
print(ma_liste)

# parcourir une liste
for fruit in fruits :
    print ("Fruit :", fruit)
# Fruit : Pomme
# Fruit : Fraise
# Fruit : Kiwi
# Fruit : Orange
# Fruit : Ananas
# Fruit : Framboise
# Fruit : Myrtille
# Fruit : Pomme

# Les fonctions avancees pour les listes

# `sorted()` trie une liste et retourne une **nouvelle** liste triée (sans modifier l'originale).

nombres = [5, 2, 8, 1, 9]

nombres_tries = sorted(nombres)
print("Tri croissant :", nombres_tries)  # [1, 2, 5, 8, 9]

nombres_tries_desc = sorted(nombres, reverse=True)
print("Tri décroissant :", nombres_tries_desc)  # [9, 8, 5, 2, 1]

# Tri selon une fonction personnalisée (ex: ordre des longueurs de mots)
mots = ["Python", "Java", "C", "JavaScript"]
mots_tries = sorted(mots, key=len)  # Trie par la longueur des mots
print("Tri par longueur de mot :", mots_tries) 

# filter Filtrer une liste selon une condition

nombres_pairs = list(filter(lambda x: x % 2 == 0, nombres))
print("Nombres pairs :", nombres_pairs) 

mots_filtres = list(filter(lambda mot: len(mot) > 4, mots))
print("Mots avec plus de 3 lettres :", mots_filtres) 

nombres_sup5 = list(filter(lambda x: x > 5, nombres))
print("Nombres supérieurs à 5 :", nombres_sup5)  # [8, 9]
