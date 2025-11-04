# fonctions anonymes ou appelé aussi lambda
#syntaxe : 
#lambda paramètres : expression

def addition_normale(x,y) :
    return x + y

addition_lambda = lambda x,y : x + y

print(addition_normale(2,3)) # 5
print(addition_lambda(2,3)) # 5

print((lambda a,b : a*b)(3,4)) # 12

#Extraction du premier caractère d'une liste
premier_caractere = lambda texte : texte[0]
print(premier_caractere("Python")) # P