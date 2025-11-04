# Exercice 12 : maximum de 3 nombres
# Créer 3 variables : nombre1, nombre2, nombre3
# Affecter des valeurs aux variables
# Créer des structures conditionnelles permettant d'afficher le maximum parmis les 3 nombres créés précédemment
# Saisir le nombre 1 : 2
# Saisir le nombre 2 : 5
# Saisir le nombre 3 : 3
# La valeur maximale est : 5

nombre1 = int(input("Saisir le nombre 1 : "))
nombre2 = int(input("Saisir le nombre 2 : "))
nombre3 = int(input("Saisir le nombre 3 : "))

if (nombre1 > nombre2) & (nombre1 > nombre3) :
    print(f"La valeur maximale est : {nombre1}")
elif (nombre2 > nombre3) & (nombre2 > nombre1) :
    print(f"La valeur maximale est : {nombre2}")
else :
    print(f"La valeur maximale est : {nombre3}")