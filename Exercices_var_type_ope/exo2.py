# Donnez les valeurs des variables A et B après exécution des instructions suivantes ?
# A = 1
# B = 2
# A = B 
# B = A
# Les deux dernières instructions permeient-elles d’échanger les valeurs de A et B ?
A = 1
B = 2
A = B # du coup A = 2
B = A # et B = 2
print(A)
print(B)
# Non, les données ne sont pas échangées, A et B sont égale à 2 l'un comme l'autre

# Ecrire un algorithme permettant d’échanger les valeurs de deux variables A et B
A = 1
B = 2
C = A
A = B
B = C
print(A)
print(B)

#solution2 : 
a = 1
b = 2
a,b = b,a #cela permet d'échanger les données 
print(a,b)