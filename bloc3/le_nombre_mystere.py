secret=37
essais=0

while True:
    nombre = int(input("donner le nombre: "))
    essais += 1

    if nombre > secret:
        print("trop grand")
    
    elif nombre < secret:
            print("trop petit")
    else:
         if nombre == secret:
            print(f"Bravo, trouvé en {essais} essais")
            break
    