import random
nombre_secret = random.randint(1, 20)
essais = 0

nombre = int(input("Ton nombre : "))

while nombre != nombre_secret:
    essais += 1

    if nombre < nombre_secret:
        print("Trop petit")
    else:
        print("Trop grand")

    nombre = int(input("Ton nombre : "))

essais += 1

print(f"Bravo, trouvé en {essais} essais")