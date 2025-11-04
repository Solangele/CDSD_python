# un dièse pour faire un commentaire
# 
# ctrl+: pour un paragraphes de commentaires

'''
les 3 guillemets sont des docs strings, utilisé pour la documentation. Les commentaires ne sont pas lus mais les doc strings sont lus par python
'''

#print
print("Hello World !!!")

#pour lancer le script, ouverture du terminal et taper "python .\demo01_variables.py"
#sinon téléchargement du package python qui permet d'avoir le bouton start en haut à droite de la console. Il suffit d'appuyer sur le bouton pour lancer le script. 

#triple guillements pour sauter des lignes
print("""Hello
      
      World 

      !!!""")

#Possibilité de mettre différents types de caractères
print(1, "test", 1.9, "coucou")


# les variables
ma_variable = 8
print(ma_variable)

#pour connaître le type de la variable qu'on utilise, on peut utiliser type, mais on doit le mettre dans un print pour afficher le résultat
var = 23 # type int
print(type(var))
var = 23.12 # type float
print(type(var))

#le type chaine
var = "23.0" # type str
print(type(var))

#le type booleen
var = True # type bool
print(type(var))

#Les comparaisons renvoient un type booléen
print(4 < 5) # True
print(5 > 4) # True
print(5 >= 5) # True
print(5 <= 5) # True
print(5 == 5) # True
print(5 != 5) # False

#pour récupérer quelque chose, utiliser input
print("Saisir un entier : ")
# ma_variable = input()
print("Vous avez saisie : ", ma_variable)
print("Le type de la variable saisie est : ", type(ma_variable)) #type str car le input retourne systématiquement une chaîne de caractère

#le cast (passer d'un type de variable à un autre)
var_int = int(ma_variable)
print(var_int)
print(type(var_int))
var_float = float(ma_variable)
print(var_float)
print(type(var_float))
var_str = str(ma_variable)
print(var_str)
print(type(var_str))

#input sur une ligne
# variable = input("Saisir quelque chose : ")
# print(variable)

variable = 2568.20916598
print(f"{variable :^7.2f}")
