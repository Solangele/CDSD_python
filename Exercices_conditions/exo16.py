# Exercice 16 : année bissextile
# Créer une variable annee de type entier
# Affecter une valeur à la variable annee
# Une année est bissextile si elle est divisible par 4 mais non divisible par 100.
# L'année est également bissextile si elle est divisible par 400
# Saisir une année : 2020
# 2020 est une année bissextile

annee = int(input("Saisir une année : "))

if (annee % 4 == 0) and (annee %100 > 0) : 
    print("C'est une année bisextile")
elif annee % 400 == 0 :
    print("C'est une année  bisextile")
else : 
    print("Ce n'est pas une année bisextile")