import mon_module

print(mon_module.saluer("Christophe"))

# en mettant juste ça au début, il va récupérer tout le code de mon_module

print("valeur de la variable  __name__ dans programme.py : ", __name__)

from random import randint
#attention mettre un from au milieu du code est une abbération

print("Nombre aléatoire entre 1 et 10 : ", randint(1,10))


import datetime as dt # importation avec un alias
print("Date et heure actuelles : ", dt.datetime.now())


