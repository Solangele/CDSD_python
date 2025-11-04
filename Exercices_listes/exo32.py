# Exercice 32 :
# Écrire un algorithme permettant de saisir 15 notes et de les afficher.
# Vous pouvez utiliser une boucle pour demander à l'utilisateur de saisir les notes,
# puis les afficher une fois toutes saisies.

notes = []
for i in range (15) :
    note = float(input(f"Saisissez la note {i + 1} : "))
    notes.append(note)

print("Notes saisies : ")
for i, note in enumerate(notes, start = 1) :
    print(f"Note {i} : {note}")

# Notes saisies :
# Note 1 : 5.0
# Note 2 : 7.0
# Note 3 : 9.0
# Note 4 : 8.0
# Note 5 : 6.0
# Note 6 : 2.0
# Note 7 : 4.0
# Note 8 : 5.0
# Note 9 : 4.0
# Note 10 : 1.0
# Note 11 : 8.0
# Note 12 : 9.0
# Note 13 : 1.0
# Note 14 : 4.0
# Note 15 : 5.0