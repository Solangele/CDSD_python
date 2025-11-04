# Exercice 17 : lettre, nombre ou caractère spécial
# Créer une variable caractere
# Affecter une valeur à la variable caractere
# Afficher un message en fonction du type du caractère (lettre, nombre, ou caractère spécial)
# Saisir un caractère : h
# h est une lettre de l'alphabet

#methode sur une chaine de caractère isalpha() et isdigit()

caractere = input("Saisir une caractère : ")

match caractere:
    case int():
        print(f"{caractere} est un nombre")
    case str.isalpha():
        print(f"{caractere} est une lettre")
    case _:
        print(f"{caractere} est un caractère spécial")
