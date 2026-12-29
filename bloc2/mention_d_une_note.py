note = float(input("La note sur 20 : "))

if note < 0 or note > 20:
    print("invalide")
elif note >= 16:
    print("très bien")
elif note >= 14:
    print("bien")
elif note >= 12:
    print("assez bien")
elif note >= 10:
    print("passable")
else:
    print("non admis")
    