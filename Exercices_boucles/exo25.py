# Exercice 25 :
# Écrivez un algorithme qui affiche les nombres de 1 à 100. Mais pour
# les multiples de 3, affichez "Fizz" à la place du nombre, pour les
# multiples de 5, affichez "Buzz". Pour les nombres qui sont à la fois
# des multiples de 3 et de 5, affichez "FizzBuzz".
#
# Exemple de sortie attendue (de 1 à 6) :
# 1
# 2
# Fizz
# 4
# Buzz
# Fizz
# ...

for i in range(1,101) :
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0 :
        print("Fizz")
    elif i % 5 == 0 :
        print("Buzz")
    else :
        print(i)

#correction 2
# for i in range(1,101) :
#     output = ""
#     if i % 3 == 0 :
#         output += "Fizz"
#     if i % 5 == 0 :
#         output += "Buzz"
#     print(output or i) # attention si on met i d'abord, il n'affichera que les nombres 
#dans ce cas, les deux comptent et seront lu, parce qu'il y a 2 if, ce n'est pas if elif.   
    
    