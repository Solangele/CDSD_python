# Exercice 29 :
# Écrire une fonction compter_lettre_a.
# Cette fonction prendra en paramètre une chaîne.
# Créer une boucle qui parcourt les lettres de la chaîne et compte le
# nombre de lettres égales à "a".
# La fonction renverra un entier.
# Exemple : compter_lettre_a("abba") # résultat : 2
# Exemple : compter_lettre_a("mixer") # résultat : 0
#
# Écrire une autre fonction sans boucle qui utilisera count à la place.

def compter_lettre_a(chaine) :
    a = 0
    for ch in chaine :
        if ch == "a" :
            a+=1
    print(f"Résultat : {a}")

compter_lettre_a("abba") # Résultat : 2
compter_lettre_a("abracadabra") # Résultat : 5
compter_lettre_a("mixer") #Résultat : 0

#autre solution : 
# def compter_lettre_a_count(chaine) :
#     return chaine.count("a")