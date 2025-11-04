# Exercice 19 : candidature
# Ecrire un programme qui permet de vérifier si un profil est valable pour une candidature
# Le profil contient trois critères :
# age : supérieur à 30 ans
# salaire demandé : maximum 40 000€
# années d'expériences : minimum 5 ans
# Afficher un message pour chaque condition non respectée
# Saisir un âge : 25
# Saisir le salaire souhaité : 34000
# Saisir le nombre d'années d'expériences : 4
# > Vous êtes trop jeune
# > Vous manquez d'expérience

age = int(input("Donnez votre âge : "))
salaire = int(input("Donnez le montant salarial souhaité : "))
experiences = int(input("Donnez le nombre d'années d'expériences passées : "))

if age >= 30 and salaire <= 40000 and experiences >= 5 :
    print("Félicitations, votre candidature est validée !")

elif age < 30 and salaire > 40000 and experiences < 5 :
    print("Vous êtes trop jeune")
    print("Vous coûtez trop cher :s")
    print("Vous manquez d'expérience")
elif age < 30 and salaire > 40000 :
    print("Vous êtes trop jeune")
    print("Vous coûtez trop cher :s")
elif salaire > 40000 and experiences < 5 :
    print("Vous coûtez trop cher :s")
    print("Vous manquez d'expérience")
elif age < 30 and experiences < 5 :
    print("Vous êtes trop jeune")
    print("Vous manquez d'expérience")
elif age < 30 :
    print("Vous êtes trop jeune")
elif salaire > 40000 :
    print("Vous coûtez trop cher :s")
else :
    print("Vous manquez d'expérience")