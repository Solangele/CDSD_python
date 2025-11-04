# Exercice 36 :
# Avec des variables de type dictionnaire dans une liste, vous réaliserez un logiciel pour stocker une série d'adresses avec :
# - numéro de voie
# - complément
# - intitulé de voie
# - commune
# - code postal
#
# Pour ce faire, vous utiliserez des clés de type string qui représenteront les différentes lignes de l'adresse dans le dictionnaire.
#
# Le logiciel devra permettre les opérations suivantes :
# 1. Ajouter une nouvelle adresse à la liste.
# 2. Éditer une adresse existante en modifiant ses informations.
# 3. Supprimer une adresse de la liste.
# 4. Visualiser l'ensemble des adresses stockées.
#
# Chaque adresse sera un dictionnaire contenant les informations suivantes :
# - 'numero' : le numéro de voie.
# - 'complement' : le complément d'adresse (facultatif).
# - 'intitule' : l'intitulé de la voie.
# - 'commune' : le nom de la commune.
# - 'code_postal' : le code postal.
#
# Le programme doit permettre à l'utilisateur de choisir quelle action réaliser, et effectuer cette action sur les adresses stockées.


liste_adresse = [{"numero" : "4", "complement" : "(facultatif)", "intitule de la voie" : "Avenue de l'horizon", "commune" : "Villeneuve d'Ascq", "code postal" : "59650"},
                     {"numero" : "12", "complement" : "ter", "intitule de la voie" : "Rue du poisson d'argent", "commune" : "Villeneuve d'Ascq", "code postal" : "59650"},
                     {"numero" : "25", "complement" : "(facultatif)", "intitule de la voie" : "chemin des girafes", "commune" : "Lille", "code postal" : "59000"}]


def case1 () : 
    numero = input("Saisissez le numero de votre voie : ")
    complement = input("Saisissez un complément si besoin, sinon tapez n : ")
    voie = input("Saisissez l'intitule de la voie : ")
    commune = input("Saisissez le nom de votre commune : ")
    code_postal = input("Saisissez votre code postal : ")
    liste_adresse2 = [{"numero" : numero, "complement" : complement, "intitule de la voie" : voie, "commune" : commune, "code postal" : code_postal}]
    liste_adresse.extend(liste_adresse2)
    print(liste_adresse)
    print("Adresse ajoutée")
    return 

def case2 () : 
    id = int(input("Saisissez l'identifiant de votre compte : "))
    print(liste_adresse[id])
    modif = input("Souhaitez-vous modifier vos informations y/n ? ")
    if modif == "y" :
        numero = input("Saisissez le numero de votre voie : ")
        complement = input("Saisissez un complément si besoin, sinon tapez n : ")
        voie = input("Saisissez l'intitule de la voie : ")
        commune = input("Saisissez le nom de votre commune : ")
        code_postal = input("Saisissez votre code postal : ")
        liste_adresse[id] = [{"numero" : numero, "complement" : complement, "intitule de la voie" : voie, "commune" : commune, "code postal" : code_postal}]
        print(liste_adresse[id])
    elif modif == "n" :
        print("Aucune modification n'a été effectuée ")
    else : 
        print("Nous n'avons pas compris votre demande.")
    return 

def case3 () :
    id2 = int(input("Saisissez l'identifiant de votre compte : "))
    delete = input("Souhaitez-vous supprimer vos informations y/n ? ")
    if delete == "y" :
        liste_adresse.pop(id2)
        print("Vos données ont été supprimées ! ")
    elif delete == "n" :
        print("Aucune suppression n'a été effectuée ")
        #print(liste_adresse)
    else : 
        print("Nous n'avons pas compris votre demande !")
    return 



def menu_log2() : 
    liste_adresse = [{"numero" : "4", "complement" : "(facultatif)", "intitule de la voie" : "Avenue de l'horizon", "commune" : "Villeneuve d'Ascq", "code postal" : "59650"},
                     {"numero" : "12", "complement" : "ter", "intitule de la voie" : "Rue du poisson d'argent", "commune" : "Villeneuve d'Ascq", "code postal" : "59650"},
                     {"numero" : "25", "complement" : "(facultatif)", "intitule de la voie" : "chemin des girafes", "commune" : "Lille", "code postal" : "59000"}]
    print(liste_adresse)
    print("Faites votre choix : ")
    print("1. Ajouter une nouvelle adresse à la liste.")
    print("2. Éditer une adresse existante en modifiant ses informations.")
    print("3. Supprimer une adresse de la liste.")
    print("4. Visualiser l'ensemble des adresses stockées.")
    choix_menu = input("Quel est votre choix ? ")
    match choix_menu :
        case "1" :
            case1()
        case "2" :
            case2()
        case "3" :
            case3()
        case "4" :
            print(liste_adresse)

menu_log2()




def menu_log () :
    liste_adresse = [{"numero" : "4", "complement" : "(facultatif)", "intitule de la voie" : "Avenue de l'horizon", "commune" : "Villeneuve d'Ascq", "code postal" : "59650"},
                     {"numero" : "12", "complement" : "ter", "intitule de la voie" : "Rue du poisson d'argent", "commune" : "Villeneuve d'Ascq", "code postal" : "59650"},
                     {"numero" : "25", "complement" : "(facultatif)", "intitule de la voie" : "chemin des girafes", "commune" : "Lille", "code postal" : "59000"}]
    print(liste_adresse)
    print("Faites votre choix : ")
    print("1. Ajouter une nouvelle adresse à la liste.")
    print("2. Éditer une adresse existante en modifiant ses informations.")
    print("3. Supprimer une adresse de la liste.")
    print("4. Visualiser l'ensemble des adresses stockées.")
    choix_menu = input("Quel est votre choix ? ")
    match choix_menu :
        case "1" :
            numero = input("Saisissez le numero de votre voie : ")
            complement = input("Saisissez un complément si besoin, sinon tapez n : ")
            voie = input("Saisissez l'intitule de la voie : ")
            commune = input("Saisissez le nom de votre commune : ")
            code_postal = input("Saisissez votre code postal : ")
            liste_adresse2 = [{"numero" : numero, "complement" : complement, "intitule de la voie" : voie, "commune" : commune, "code postal" : code_postal}]
            liste_adresse.extend(liste_adresse2)
            print(liste_adresse)
        case "2" :
            id = int(input("Saisissez l'identifiant de votre compte : "))
            print(liste_adresse[id])
            modif = input("Souhaitez-vous modifier vos informations y/n ? ")
            if modif == "y" :
                numero = input("Saisissez le numero de votre voie : ")
                complement = input("Saisissez un complément si besoin, sinon tapez n : ")
                voie = input("Saisissez l'intitule de la voie : ")
                commune = input("Saisissez le nom de votre commune : ")
                code_postal = input("Saisissez votre code postal : ")
                liste_adresse[id] = [{"numero" : numero, "complement" : complement, "intitule de la voie" : voie, "commune" : commune, "code postal" : code_postal}]
                print(liste_adresse[id])
            elif modif == "n" :
                print("Aucune modification n'a été effectuée ")
            else : 
                print("Nous n'avons pas compris votre demande.")
        case "3" :
            id2 = int(input("Saisissez l'identifiant de votre compte : "))
            delete = input("Souhaitez-vous supprimer vos informations y/n ? ")
            if delete == "y" :
                liste_adresse.pop(id2)
                print("Vos données ont été supprimées ! ")
            elif delete == "n" :
                print("Aucune suppression n'a été effectuée ")
                #print(liste_adresse)
            else : 
                print("Nous n'avons pas compris votre demande !")
        case "4" :
            print(liste_adresse)
                

#menu_log()

