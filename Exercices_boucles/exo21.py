# Exercice :
# Réaliser un programme permettant à l'utilisateur d'entrer comme données :
# - Une population initiale.
# - Un taux d'accroissement.
# - Une population visée.
# Ce programme permettra à l'utilisateur de savoir en combien de temps la population visée sera atteinte.
#10 000 x (1+0,04)
pop_ini = int(input("Saisissez la population initiale : "))
accroissement = float(input("Saisissez le taux d'accroissement : "))
pop_visee = int(input("Saisissez la populaition souhaitée : "))
pop = pop_ini
annee = 0
while pop < pop_visee :
    pop = pop * (1 + (accroissement/100))
    annee+=1

print(f"La population sera atteinte en {annee} années")