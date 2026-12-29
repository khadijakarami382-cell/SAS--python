a=float(input("le premier produit "))
b=float(input("le deuxiem produit "))
if a==0 and b==0:
    print("produit nul")
else:
    (a>0 and b>0) or (a<0 and b<0)
    print("produit positif")
    print("print négatif")