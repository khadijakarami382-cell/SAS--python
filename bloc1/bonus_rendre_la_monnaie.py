montant = int(input("Monnaie à rendre : "))

billet_50 = montant // 50
montant = montant % 50
billet_20 =montant//20
montant=montant % 20
piece_10= montant //10
montant = montant %10
piece_5 = montant //5
montant = montant%5
piece_2= montant//2
montant=montant%2
piece_1=montant//1
montant=montant%1
print("Billets de 50 :", billet_50)
print("Billets de 20 :", billet_20)
print("Pièces de 10 :", piece_10)
print("Pièces de 5 :", piece_5)
print("Pièces de 2 :", piece_2)
print("Pièces de 1 :", piece_1)