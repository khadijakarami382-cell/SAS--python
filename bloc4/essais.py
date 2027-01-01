#EX1
def double(x) :
    return x * 2
print(double(4))
print(double (10)+1)
#EX2
def double_affiche (x):
    print( x * 2)
a= double_affiche (4)
b= double (4)
print( "a =" , a )
print("b =", b, "et b + 1 =", b + 1)
#EX3
def prix_et_remise(prix):
    return prix, prix * 0.2
prix, remise = prix_et_remise(100)
print(prix, remise)
#EX4
def double (x):
    return x * 2
assert double (0) == 0
assert double (4) == 8 
assert  double (-1) == -2 
print("tout va bien ")