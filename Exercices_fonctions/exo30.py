# Exercice 30 :
# Ce programme demande à l'utilisateur de saisir une chaîne d'ADN ainsi qu'une séquence d'ADN,
# puis retourne le nombre d'occurrences de cette séquence dans la chaîne d'ADN.
# 
# **Clarification :** Malgré les termes "chaîne d'ADN" et "séquence d'ADN", il s'agit en réalité
# de rechercher une sous-chaîne (séquence) dans une autre chaîne de caractères.
# Vous devez simplement compter combien de fois une séquence donnée apparaît dans la chaîne.
#
# La chaîne et la séquence seront composées uniquement des lettres suivantes : 'a', 't', 'c', 'g'.
#
# 1. Écrire une fonction `vérification_adn` qui permet de renvoyer la valeur True si la chaîne d'ADN est valide
#    (c'est-à-dire qu'elle contient uniquement les caractères 'a', 't', 'c', 'g'), False si elle est invalide.
#
# 2. Écrire une fonction `saisie_adn` qui récupère la saisie de l'utilisateur, vérifie sa validité
#    et renvoie une chaîne d'ADN valide sous forme de chaîne.
#
# 3. Écrire une fonction `proportion` qui reçoit deux paramètres : une chaîne d'ADN et une séquence d'ADN.
#    Elle renverra le nombre d'occurrences de la séquence dans la chaîne, autrement dit, combien de fois
#    cette sous-chaîne apparaît dans la chaîne principale.
#
# 4. Créer des instructions pour tester le programme, en vérifiant que l'utilisateur peut saisir une chaîne et une séquence
#    et que le programme renvoie le bon nombre d'occurrences de cette séquence dans la chaîne.

# def verification_adn (chaine) :
#     for ch in chaine :
#         if ch not in "acgt" :
#             return False             
#     return True

    

# print(verification_adn("atcgcgta")) # True
# print(verification_adn("abba")) # False


# def saisie_adn() : 
#     adn_input = input("Saisir une chaîne ADN : ").lower()
#     verification_adn(adn_input)
#     if verification_adn(adn_input) == False : 
#         print("La chaine ADN est incorrecte")
#     else : 
#         print("La chaine ADN est correcte")
        
# saisie_adn()


def proportion(chaine, sequence) :
    nb_sequ = chaine.count(sequence)
    print(f"Il y a {nb_sequ} fois {sequence} dans {chaine}")
    return nb_sequ

proportion("acgtacgt", "acgt") # Il y a 2 fois acgt dans acgtacgt
proportion("atgatcatgatg","atg") # Il y a 3 fois ATG dans ATGATCATGATG


def programme_principal() :
    chaine_input = input("Saisir une chaîne ADN : ")
    sequence_input = input("Saisir une sequence ADN : ")
    nb_sequ_input = chaine_input.count(sequence_input)
    print(f"Il y a {nb_sequ_input} fois {sequence_input} dans {chaine_input}")
    return nb_sequ_input
programme_principal()


#avec l'appel de la fonction proportion
# def programme_principal() :
#     chaine_input = input("Saisir une chaîne ADN : ")
#     sequence_input = input("Saisir une sequence ADN : ")
#     nb_sequ_input = proportion(chaine_input,sequence_input)
#     print(f"Il y a {nb_sequ_input} fois {sequence_input} dans {chaine_input}")
#     return nb_sequ_input
# programme_principal()
