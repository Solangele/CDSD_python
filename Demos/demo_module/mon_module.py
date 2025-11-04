# fonction slaluer

def saluer (nom) :
    #afficher un message de salutation
    return f"Bonjour {nom}"
#appel de la fonction 




def addition(a , b) :
    # retourne la somme de deux nombres
    return a + b # attention dès qu'on met return, le programme s'arrête



if __name__ == "__main__" :
    print(saluer("Toto"))
    print("test addition : ",  addition(3,5))
    print("valeur de la variable  __name__ dans mon_module.py : ", __name__)