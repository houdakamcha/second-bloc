nombre=int(input("donner un nombre :"))
if nombre % 2 == 0:
    print("le nombre est pair")
else:
    print("le nombre est impair")    
note=int(input(" saisir un note :"))
if note >=0 and note >=20:
    if note >=10:
        print("la note est superieur a 10")
    elif note>=14:
        print("la note est superieur a 14")
    else   :
        print("la note est inferieur a 10")
else   :
    print(" la note est hors intervalle")    
          
    

       