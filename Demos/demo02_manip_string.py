#concaténation, pour mettre à la suite des strings
str1 = "chaine 1"
str2 = "chaine 2"
str3 = "chaine 3"

print(str1 + " " +str2) #avec le + pas d'espace, avec la virgule il y a des espaces
print(str1, str2, str3)

str4 = "str1 : " + str1, "str2 : " + str2
print(str4)

#concaténation avec des entiers
mon_entier = 37
ma_chaine = "J'ai "
ma_chaine2 = " ans."
print(ma_chaine + str(mon_entier) + ma_chaine2)
print(ma_chaine, mon_entier, ma_chaine2)

#chaine formatées
#.format
prenom = "Toto"
ma_chaine_formatee = "J'ai {0} ans et je m'appelle {1} (age = {0})".format(mon_entier, prenom)
print(ma_chaine_formatee)
ma_chaine_formatee2 = f"J'ai{mon_entier} ans et je m'appelle {prenom} age = {mon_entier}"
print(ma_chaine_formatee2)

#caracteres speciaux
#retour à la ligne \n
chaine = "Ligne 1\nLigne 2\nLigne 3"
print(chaine)

#tabulation
chaine2 = "Ligne 1\tLigne 2\tLigne 3"
print(chaine2)

#Les guillements
chaine3 = "L'alouette"
print(chaine3)
chaine4 = 'L\'alouette' # \ sinon il va considérer l'apostrophe comme une guillemet simple

#Découpage de chaines
chaine5 = "abcdefghi"

#récupérer un seul caractère avec son indice :
print(chaine5[2]) # va donner c
#print(chaine5[99]) #va donner une erreur car hors du nombre
print(chaine5[0] + chaine5[8]) #ai

#Découper une chaine avec un début et une fin
print(chaine5[0:4]) #abcd
print(chaine5[:4]) #si rien n'est indiqué c'est 0 par défaut donc c'est idem que précédent abcd
print(chaine5[2:4]) #cd
print(chaine5[:]) #si pas de début ou fin, on prends tout donc abcdefghi


#découpe une chaine avec un pas
#chaine[debut:fin:pas]
print(chaine5[::2]) #acegi
print(chaine5[-2]) #h ne commence pas à 0 mais à 1 et part de la fin
