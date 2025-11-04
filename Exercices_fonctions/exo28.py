# Exercice 28 :
# Écrire une fonction quelle_heure.
# Cette fonction aura un paramètre heure de type str.
# Ce paramètre aura "12h00" comme valeur par défaut.
# La fonction ne retournera aucun résultat mais affichera l'heure
# avec la fonction print().
# Exemple : quelle_heure() # résultat : "il est 12h00"
# Exemple : quelle_heure("14h00") # résultat : "il est 14h00"

def quelle_heure(heure = "12h00") -> str:
    print(f"Il est {heure}")

quelle_heure() #Il est 12h00
quelle_heure("14h00") # Il est 14h00
 
quelle_heure2 = lambda heure="12h00" : f"Il est {heure}"
print(quelle_heure2()) #Il est 12h00
print(quelle_heure2("14h00")) # Il est 14h00