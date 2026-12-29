nombre1=int(input("premier nombre :"))
nombre2=int(input("deuxieme nombre :"))
if nombre1 == 0 or nombre2 == 0 :
    print("produit null")
elif (nombre1 > 0 and nombre2 > 0) or(nombre1 < 0 and nombre2 < 0):
    print("produit positif")#or ya3ni ila tha9a9 wahd fdok chorot 
else:
    print("produit negatif")