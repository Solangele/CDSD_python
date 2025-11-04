# Exercice 24 :
# Soit un capital `c` placé à un taux `t`. On veut connaître le nombre
# d'années nécessaire au doublement de ce capital.
# Exemple de calcul (le taux est de 4%, soit 0,04) :
# Cn = 10 000 x (1+0,04)^5 = 12 166 euros, soit un gain de 2 166 euros.

c = int(input("Enter votre capital : "))
t = float(input("Entrer votre taux : "))
annee = 0
c_final = c

while c_final < (c*2) :
    c_final = c_final * (1+(t/100))
    annee +=1
print(f"Il faudra {annee} années pour doubler votre capital")